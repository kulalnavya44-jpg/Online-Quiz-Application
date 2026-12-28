"""
QuizMaster AI Agent Backend
---------------------------
Integrates the official OpenAI Python SDK with Streamlit secrets to power
an intelligent Python tutor and quiz performance analyzer.

The OpenAI API key is loaded strictly from `.streamlit/secrets.toml`
(or Streamlit Community Cloud Secrets) and is never hardcoded or exposed.
"""

import streamlit as st
from openai import (
    APIConnectionError,
    APIError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    OpenAI,
    RateLimitError,
)

# Currently supported, fast OpenAI model (can be overridden via OPENAI_MODEL in secrets.toml)
DEFAULT_MODEL = "gpt-6-luna"

# Values treated as unconfigured placeholders
_PLACEHOLDER_KEYS = {
    "",
    "YOUR_OPENAI_API_KEY_HERE",
    "your-openai-api-key-here",
    "sk-your-key-here",
}

MISSING_KEY_MESSAGE = (
    "⚠️ **OpenAI API key is not configured yet.**\n\n"
    "Add your real key to `.streamlit/secrets.toml`:\n"
    "```toml\n"
    'OPENAI_API_KEY = "sk-your-real-key"\n'
    "```\n"
    "Then restart the app (`streamlit run app.py`) to enable live AI responses. "
    "Do not commit `.streamlit/secrets.toml` to GitHub."
)


# -----------------------------
# 1. Secure Configuration Helpers
# -----------------------------
def get_openai_api_key():
    """Read the OpenAI API key safely from Streamlit secrets."""
    try:
        key = str(st.secrets.get("OPENAI_API_KEY", "")).strip()
    except Exception:
        return None

    if not key or key in _PLACEHOLDER_KEYS:
        return None
    return key


def get_openai_model():
    """Return the configured OpenAI model name from secrets or the default."""
    try:
        model = str(st.secrets.get("OPENAI_MODEL", "")).strip()
        if model:
            return model
    except Exception:
        pass
    return DEFAULT_MODEL


def is_api_key_configured():
    """Return True if a non-placeholder OpenAI API key is available."""
    return get_openai_api_key() is not None


def get_openai_client():
    """Create and return an authenticated OpenAI client instance."""
    api_key = get_openai_api_key()
    if not api_key:
        raise ValueError("OPENAI_API_KEY is missing or still set to a placeholder.")
    return OpenAI(api_key=api_key, timeout=30.0)


# -----------------------------
# 2. Topic & Score Analysis Helper
# -----------------------------
def extract_weak_topics(quiz_results):
    """
    Analyze per-topic performance from quiz_results dict.

    Expected optional keys in quiz_results:
    - items: list of dicts containing "question", "topic", "user_answer",
      "correct_answer", and "is_correct".

    Returns a dictionary with:
    - topic_stats: list sorted from weakest to strongest
    - strong_topics: topics with 100% accuracy
    - weak_topics: topics with accuracy below 100%
    - incorrect_items: list of missed question dicts
    """
    items = (quiz_results or {}).get("items", [])
    topic_counts = {}
    incorrect_items = []

    for item in items:
        topic = item.get("topic") or "General"
        if topic not in topic_counts:
            topic_counts[topic] = {"correct": 0, "total": 0}

        topic_counts[topic]["total"] += 1
        if item.get("is_correct"):
            topic_counts[topic]["correct"] += 1
        else:
            incorrect_items.append(item)

    topic_stats = []
    for topic, counts in topic_counts.items():
        total = counts["total"]
        correct = counts["correct"]
        accuracy = (correct / total * 100) if total > 0 else 0.0
        topic_stats.append(
            {
                "topic": topic,
                "correct": correct,
                "total": total,
                "percentage": accuracy,
            }
        )

    topic_stats.sort(key=lambda entry: (entry["percentage"], entry["topic"]))
    strong_topics = [entry["topic"] for entry in topic_stats if entry["percentage"] == 100]
    weak_topics = [entry["topic"] for entry in topic_stats if entry["percentage"] < 100]

    return {
        "topic_stats": topic_stats,
        "strong_topics": strong_topics,
        "weak_topics": weak_topics,
        "incorrect_items": incorrect_items,
    }


def _build_quiz_context_text(score=None, total=None, quiz_results=None, student_name=""):
    """Format student score and weak topics as concise context for the AI prompt."""
    lines = []
    if student_name:
        lines.append(f"Student Name: {student_name}")

    if score is not None and total is not None and total > 0:
        percentage = (score / total) * 100
        lines.append(f"Latest Quiz Score: {score}/{total} ({percentage:.0f}%)")

    if quiz_results:
        breakdown = extract_weak_topics(quiz_results)
        if breakdown["strong_topics"]:
            lines.append("Strong Topics: " + ", ".join(breakdown["strong_topics"]))
        if breakdown["weak_topics"]:
            lines.append("Weak Topics: " + ", ".join(breakdown["weak_topics"]))
        if breakdown["incorrect_items"]:
            lines.append("Incorrectly Answered Questions:")
            for missed in breakdown["incorrect_items"]:
                lines.append(
                    f"- [{missed.get('topic', 'General')}] {missed.get('question')} "
                    f"(Student answered: {missed.get('user_answer')}; "
                    f"Correct answer: {missed.get('correct_answer')})"
                )

    return "\n".join(lines) if lines else "No quiz has been submitted yet."


def _format_recent_history(chat_history, max_messages=6):
    """Format the most recent chat messages so the agent keeps conversation context."""
    if not chat_history:
        return ""

    recent = chat_history[-max_messages:]
    formatted = []
    for msg in recent:
        role = "Student" if msg.get("role") == "user" else "QuizMaster"
        content = str(msg.get("content", "")).strip()
        if content:
            formatted.append(f"{role}: {content[:500]}")
    return "\n".join(formatted)


# -----------------------------
# 3. Core OpenAI Request Wrapper
# -----------------------------
def _call_openai(instructions, user_input, max_output_tokens=700):
    """
    Send a request to OpenAI using the official Responses API.

    Returns (success: bool, message: str). Errors are caught and turned into
    safe, beginner-friendly messages without exposing credentials.
    """
    try:
        client = get_openai_client()
        response = client.responses.create(
            model=get_openai_model(),
            instructions=instructions,
            input=user_input,
            max_output_tokens=max_output_tokens,
        )
        text = (getattr(response, "output_text", "") or "").strip()
        if not text:
            return False, "⚠️ The AI agent returned an empty response. Please try asking again."
        return True, text

    except ValueError:
        return False, MISSING_KEY_MESSAGE
    except AuthenticationError:
        return (
            False,
            "⚠️ **Authentication failed.** Your OpenAI API key appears invalid or revoked. "
            "Please check `OPENAI_API_KEY` in `.streamlit/secrets.toml`.",
        )
    except RateLimitError:
        return (
            False,
            "⚠️ **Rate limit or quota reached.** Please wait a moment and try again, "
            "or check your OpenAI billing/usage limits.",
        )
    except APITimeoutError:
        return (
            False,
            "⚠️ **Request timed out.** The OpenAI server took too long to respond. Please try again.",
        )
    except APIConnectionError:
        return (
            False,
            "⚠️ **Network error.** Could not connect to OpenAI. Check your internet connection and retry.",
        )
    except APIStatusError as exc:
        return (
            False,
            f"⚠️ **OpenAI API error (HTTP {exc.status_code}).** "
            "Please verify the configured model and try again.",
        )
    except APIError:
        return (
            False,
            "⚠️ **OpenAI API error.** Something went wrong while generating the response. Please try again.",
        )
    except Exception:
        return (
            False,
            "⚠️ **Unexpected error.** Could not reach QuizMaster AI right now. Please try again.",
        )


# -----------------------------
# 4. Public QuizMaster AI Agent API
# -----------------------------
def quiz_agent(
    question,
    score=None,
    total=None,
    quiz_results=None,
    chat_history=None,
    student_name="",
):
    """
    Answer a student question using the OpenAI-powered QuizMaster AI Agent.

    Backward-compatible with quiz_agent(question, score=None, total=None).
    """
    cleaned_question = str(question or "").strip()
    if not cleaned_question:
        return "Please enter a question for QuizMaster AI Agent."

    instructions = (
        "You are QuizMaster AI Agent, a friendly, patient Python and computer science tutor "
        "embedded inside a beginner-friendly Online Quiz Application.\n"
        "Guidelines:\n"
        "- Explain concepts in clear, simple language suitable for beginners.\n"
        "- Include short, easy-to-read Python code examples whenever helpful.\n"
        "- If the student asks for practice questions, generate clear MCQs or short coding prompts with answers hidden or clearly separated.\n"
        "- If quiz score and incorrect answers are provided and the student asks about their performance, "
        "analyze weak topics, recommend areas to revise, and give encouraging personalized feedback.\n"
        "- Keep responses concise, well-formatted in Markdown, and positive."
    )

    context_block = _build_quiz_context_text(
        score=score,
        total=total,
        quiz_results=quiz_results,
        student_name=student_name,
    )
    history_block = _format_recent_history(chat_history)

    prompt_parts = [f"Quiz Context:\n{context_block}"]
    if history_block:
        prompt_parts.append(f"Recent Conversation:\n{history_block}")
    prompt_parts.append(f"Student Question: {cleaned_question}")

    _, reply = _call_openai(instructions, "\n\n".join(prompt_parts), max_output_tokens=650)
    return reply


def analyze_performance(score, total, quiz_results=None, student_name=""):
    """
    Analyze student quiz performance with OpenAI and return personalized feedback.

    If the OpenAI API is unavailable or unconfigured, returns a clear notice along
    with a local score & weak-topic summary calculated from the submitted answers.
    """
    if total is None or total <= 0:
        return "No quiz questions are available for analysis."

    percentage = (score / total) * 100
    breakdown = extract_weak_topics(quiz_results) if quiz_results else None

    instructions = (
        "You are QuizMaster AI Agent reviewing a student's completed quiz.\n"
        "Provide concise, encouraging, beginner-friendly Markdown feedback with these sections:\n"
        "1. **Performance Summary** (reference exact score and percentage)\n"
        "2. **Weak Topics & Mistakes** (based only on the incorrect answers and topics provided; praise if 100%)\n"
        "3. **Recommended Topics to Improve** (practical next steps)\n"
        "4. **Personalized Tip** (1–2 motivating sentences)"
    )

    context_block = _build_quiz_context_text(
        score=score,
        total=total,
        quiz_results=quiz_results,
        student_name=student_name,
    )
    user_input = (
        f"{context_block}\n\n"
        "Please analyze this student's quiz performance and provide personalized learning feedback."
    )

    success, ai_feedback = _call_openai(instructions, user_input, max_output_tokens=650)
    if success:
        return ai_feedback

    # Honest local fallback summary when OpenAI cannot be reached
    lines = [
        ai_feedback,
        "",
        "---",
        f"**Local Score Summary (not AI-generated):** You scored **{score}/{total} ({percentage:.0f}%)**.",
    ]
    if breakdown and breakdown["weak_topics"]:
        lines.append("**Topics to revise:** " + ", ".join(breakdown["weak_topics"]))
    elif percentage == 100:
        lines.append("**Topics to revise:** None — you answered every question correctly!")
    return "\n".join(lines)


def generate_practice_questions(weak_topics=None, score=None, total=None):
    """Generate tailored practice questions using OpenAI based on weak topics."""
    topics_text = (
        ", ".join(weak_topics)
        if weak_topics
        else "beginner Python (variables, data types, loops, functions, lists)"
    )
    score_line = f"Student score: {score}/{total}.\n" if (score is not None and total) else ""

    instructions = (
        "You are QuizMaster AI Agent creating beginner-friendly practice questions.\n"
        "Generate exactly 3 multiple-choice questions (4 options each: A, B, C, D) focused on the given topics.\n"
        "List the answers with a 1-sentence explanation under an **Answer Key** heading at the bottom."
    )
    user_input = (
        f"{score_line}"
        f"Target topics: {topics_text}\n\n"
        "Create 3 clear, accurate practice questions tailored to this student."
    )

    _, reply = _call_openai(instructions, user_input, max_output_tokens=750)
    return reply
