import html
import textwrap
import streamlit as st

from ai_assistant import (
    analyze_performance,
    extract_weak_topics,
    generate_practice_questions,
    get_openai_model,
    is_api_key_configured,
    quiz_agent,
)

# -----------------------------
# 1. Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Online Quiz Application",
    page_icon="🎓",
    layout="centered",
)

# -----------------------------
# 2. Frontend CSS Styling
# -----------------------------
st.markdown(
    textwrap.dedent(
        """\
        <style>
        /* Page background and readable base text */
        .stApp {
            background: linear-gradient(135deg, #f0f4ff 0%, #f8fafc 50%, #eef2ff 100%);
            color: #1e293b;
        }
        /* Main container spacing */
        .block-container {
            max-width: 780px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }
        /* Hero header card on home page */
        .hero-card {
            background: linear-gradient(135deg, #4f46e5 0%, #6366f1 55%, #818cf8 100%);
            color: #ffffff;
            padding: 2.5rem 2rem;
            border-radius: 20px;
            text-align: center;
            box-shadow: 0 12px 30px rgba(79, 70, 229, 0.22);
            margin-bottom: 1.5rem;
        }
        .hero-title {
            font-size: 2.3rem;
            font-weight: 800;
            margin: 0 0 0.6rem 0;
            letter-spacing: -0.02em;
        }
        .hero-subtitle {
            font-size: 1.08rem;
            margin: 0;
            opacity: 0.94;
            line-height: 1.5;
        }
        /* Info cards row */
        .info-grid {
            display: flex;
            gap: 1rem;
            margin-bottom: 1.5rem;
            flex-wrap: wrap;
        }
        .info-box {
            flex: 1;
            min-width: 160px;
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
            padding: 1rem;
            text-align: center;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
        }
        .info-number {
            font-size: 1.45rem;
            font-weight: 800;
            color: #4f46e5;
            margin-bottom: 0.2rem;
        }
        .info-label {
            font-size: 0.9rem;
            color: #475569;
            font-weight: 600;
        }
        /* General white card */
        .card {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 1.4rem 1.6rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
        }
        .card-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: #1e293b;
            margin: 0 0 0.4rem 0;
        }
        .card-text {
            font-size: 0.95rem;
            color: #475569;
            margin: 0;
            line-height: 1.6;
        }
        /* Quiz header bar */
        .quiz-banner {
            background-color: #ffffff;
            border-left: 6px solid #4f46e5;
            border-radius: 14px;
            padding: 1rem 1.3rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.05);
        }
        .quiz-banner h2 {
            margin: 0 0 0.25rem 0;
            font-size: 1.45rem;
            color: #1e293b;
        }
        .quiz-banner p {
            margin: 0;
            color: #475569;
            font-size: 0.95rem;
        }
        .usn-badge {
            display: inline-block;
            background-color: #eef2ff;
            color: #4338ca;
            font-weight: 700;
            font-size: 0.82rem;
            padding: 0.2rem 0.7rem;
            border-radius: 999px;
            margin-top: 0.35rem;
        }
        /* Question heading */
        .question-box {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
            padding: 0.9rem 1.2rem;
            margin-top: 1.1rem;
            margin-bottom: 0.4rem;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        }
        .question-number {
            display: inline-block;
            background-color: #eef2ff;
            color: #4338ca;
            font-weight: 700;
            font-size: 0.8rem;
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            margin-bottom: 0.4rem;
        }
        .question-text {
            font-size: 1.05rem;
            font-weight: 600;
            color: #0f172a;
            margin: 0;
        }
        /* Score summary banner */
        .result-hero {
            background: linear-gradient(135deg, #4f46e5 0%, #6366f1 100%);
            color: #ffffff;
            border-radius: 20px;
            padding: 2rem 1.5rem;
            text-align: center;
            box-shadow: 0 12px 28px rgba(79, 70, 229, 0.22);
            margin-bottom: 1.2rem;
        }
        .result-hero h1 {
            margin: 0 0 0.3rem 0;
            font-size: 2rem;
        }
        .result-hero p {
            margin: 0.2rem 0 0 0;
            font-size: 1.02rem;
            opacity: 0.95;
        }
        /* Answer review cards */
        .review-card {
            border-radius: 14px;
            padding: 1rem 1.2rem;
            margin-bottom: 0.85rem;
            border: 1px solid #e2e8f0;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
        }
        .review-correct {
            background-color: #f0fdf4;
            border: 1px solid #bbf7d0;
            border-left: 6px solid #16a34a;
        }
        .review-wrong {
            background-color: #fef2f2;
            border: 1px solid #fecaca;
            border-left: 6px solid #dc2626;
        }
        .review-status {
            font-size: 0.85rem;
            font-weight: 700;
            margin-bottom: 0.35rem;
        }
        .status-correct {
            color: #15803d;
        }
        .status-wrong {
            color: #b91c1c;
        }
        .review-question {
            font-size: 1rem;
            font-weight: 600;
            color: #0f172a;
            margin: 0 0 0.45rem 0;
        }
        .review-detail {
            font-size: 0.92rem;
            color: #334155;
            margin: 0.15rem 0;
        }
        /* QuizMaster AI Agent section */
        .agent-header {
            background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
            color: #ffffff;
            border-radius: 16px;
            padding: 1.25rem 1.4rem;
            margin-top: 0.5rem;
            margin-bottom: 0.85rem;
            box-shadow: 0 8px 22px rgba(79, 70, 229, 0.2);
        }
        .agent-header h3 {
            margin: 0 0 0.25rem 0;
            font-size: 1.35rem;
            color: #ffffff !important;
        }
        .agent-header p {
            margin: 0;
            font-size: 0.94rem;
            opacity: 0.94;
            color: #ffffff !important;
        }
        .status-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 0.65rem;
        }
        .agent-badge {
            display: inline-block;
            background-color: #eef2ff;
            color: #3730a3;
            border: 1px solid #c7d2fe;
            border-radius: 999px;
            padding: 0.25rem 0.75rem;
            font-size: 0.8rem;
            font-weight: 600;
        }
        .badge-ok {
            background-color: #dcfce7;
            color: #166534;
            border-color: #bbf7d0;
        }
        .badge-warn {
            background-color: #fef3c7;
            color: #92400e;
            border-color: #fde68a;
        }
        /* Topic performance pills */
        .topic-pill {
            display: inline-block;
            padding: 0.18rem 0.6rem;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 700;
            margin-left: 0.35rem;
        }
        .pill-strong {
            background-color: #dcfce7;
            color: #166534;
        }
        .pill-weak {
            background-color: #fee2e2;
            color: #991b1b;
        }
        /* AI recommendation & practice cards */
        .coach-card {
            background: linear-gradient(135deg, #f5f3ff 0%, #eef2ff 100%);
            border: 1px solid #c7d2fe;
            border-left: 6px solid #6366f1;
            border-radius: 16px;
            padding: 1.2rem 1.4rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 12px rgba(79, 70, 229, 0.08);
            color: #1e293b;
        }
        /* Clean readable chat messages */
        [data-testid="stChatMessage"] {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
            padding: 0.7rem 0.9rem;
            margin-bottom: 0.55rem;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
        }
        [data-testid="stChatMessage"] p,
        [data-testid="stChatMessage"] li {
            color: #1e293b;
        }
        /* Keep headings and widget labels readable on the light background */
        .stApp .stRadio label,
        .stApp .stTextInput label,
        .stApp h2,
        .stApp h3 {
            color: #1e293b;
        }
        /* Keep white text inside gradient hero banners */
        .hero-card p, .result-hero p, .hero-card h1, .result-hero h1 {
            color: #ffffff;
        }
        /* Primary button styling */
        .stButton > button,
        .stFormSubmitButton > button {
            background-color: #4f46e5;
            color: #ffffff;
            border: none;
            border-radius: 12px;
            padding: 0.6rem 1.2rem;
            font-size: 0.96rem;
            font-weight: 600;
            width: 100%;
            transition: background-color 0.2s ease, transform 0.1s ease;
            box-shadow: 0 4px 12px rgba(79, 70, 229, 0.2);
        }
        .stButton > button:hover,
        .stFormSubmitButton > button:hover {
            background-color: #4338ca;
            color: #ffffff;
            transform: translateY(-1px);
        }
        .stButton > button p,
        .stFormSubmitButton > button p {
            color: #ffffff;
        }
        /* Responsive tweaks for smaller screens */
        @media (max-width: 640px) {
            .block-container {
                padding-top: 1rem;
                padding-left: 1rem;
                padding-right: 1rem;
            }
            .hero-card {
                padding: 1.8rem 1.2rem;
            }
            .hero-title {
                font-size: 1.75rem;
            }
            .info-grid {
                flex-direction: column;
            }
        }
        </style>
        """
    ),
    unsafe_allow_html=True,
)

# -----------------------------
# 3. Backend Quiz Data & Logic
# -----------------------------
QUESTIONS = [
    {
        "question": "Which programming language is used to build this quiz application?",
        "options": ["Java", "Python", "C++", "Ruby"],
        "answer": "Python",
        "topic": "Python Basics",
    },
    {
        "question": "What does HTML stand for?",
        "options": [
            "Hyper Text Markup Language",
            "High Tech Modern Language",
            "Hyper Transfer Machine Language",
            "Home Tool Markup Language",
        ],
        "answer": "Hyper Text Markup Language",
        "topic": "HTML & Web Basics",
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Jupiter", "Mars", "Saturn"],
        "answer": "Mars",
        "topic": "Space & Planets",
    },
    {
        "question": "What is the capital city of France?",
        "options": ["Rome", "Berlin", "Madrid", "Paris"],
        "answer": "Paris",
        "topic": "World Geography",
    },
    {
        "question": "Which data type stores True or False values in Python?",
        "options": ["int", "str", "bool", "float"],
        "answer": "bool",
        "topic": "Python Data Types",
    },
    {
        "question": "How many continents are there on Earth?",
        "options": ["5", "6", "7", "8"],
        "answer": "7",
        "topic": "World Geography",
    },
    {
        "question": "Which symbol is used for a single-line comment in Python?",
        "options": ["//", "#", "/*", "--"],
        "answer": "#",
        "topic": "Python Basics",
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
        "answer": "Pacific Ocean",
        "topic": "World Geography",
    },
    {
        "question": "Which CSS property is used to change the text color of an element?",
        "options": ["font-color", "color", "text-style", "background-color"],
        "answer": "color",
        "topic": "CSS Styling",
    },
    {
        "question": "What is the result of 8 × 7?",
        "options": ["54", "56", "58", "64"],
        "answer": "56",
        "topic": "Basic Math",
    },
]

TOTAL_QUESTIONS = len(QUESTIONS)

WELCOME_MESSAGE = (
    "Hi! I am **QuizMaster AI Agent** 🤖 (powered by OpenAI).\n\n"
    "Ask me any Python or quiz topic question in simple language, request code examples, "
    "or ask for practice questions! After you submit the quiz, I can analyze your score, "
    "spot weak topics, and give personalized learning feedback."
)


def evaluate_quiz(questions, answers):
    """Verify student answers and compute score, percentage, and topic breakdown."""
    total = len(questions)
    score = 0
    items = []

    for index, item in enumerate(questions):
        user_answer = answers.get(index)
        correct_answer = item["answer"]
        is_correct = user_answer == correct_answer
        if is_correct:
            score += 1

        items.append(
            {
                "number": index + 1,
                "question": item["question"],
                "topic": item.get("topic", "General"),
                "user_answer": user_answer if user_answer is not None else "Not answered",
                "correct_answer": correct_answer,
                "is_correct": is_correct,
            }
        )

    wrong_count = total - score
    percentage = (score / total * 100) if total > 0 else 0.0
    breakdown = extract_weak_topics({"items": items})

    return {
        "score": score,
        "total": total,
        "wrong_count": wrong_count,
        "percentage": percentage,
        "items": items,
        "topic_stats": breakdown["topic_stats"],
        "strong_topics": breakdown["strong_topics"],
        "weak_topics": breakdown["weak_topics"],
    }


def initialize_session_state():
    """Create default session state values on first load."""
    defaults = {
        "page": "home",
        "student_name": "",
        "student_usn": "",
        "answers": {},
        "quiz_results": None,
        "performance_feedback": "",
        "generated_practice": "",
        "chat_messages": [{"role": "assistant", "content": WELCOME_MESSAGE}],
        "analysis_announced": False,
        "balloons_shown": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def restart_quiz():
    """Reset all quiz data, student details, AI cache, and chat history."""
    st.session_state.page = "home"
    st.session_state.student_name = ""
    st.session_state.student_usn = ""
    st.session_state.answers = {}
    st.session_state.quiz_results = None
    st.session_state.performance_feedback = ""
    st.session_state.generated_practice = ""
    st.session_state.analysis_announced = False
    st.session_state.balloons_shown = False
    st.session_state.chat_messages = [
        {"role": "assistant", "content": WELCOME_MESSAGE}
    ]
    for index in range(TOTAL_QUESTIONS):
        key = f"question_{index}"
        if key in st.session_state:
            del st.session_state[key]


def ask_quizmaster(user_question, quiz_results=None):
    """Send a student question to OpenAI QuizMaster AI Agent and save chat history."""
    cleaned = user_question.strip()
    if not cleaned:
        return

    prior_history = list(st.session_state.chat_messages)
    st.session_state.chat_messages.append({"role": "user", "content": cleaned})

    score = quiz_results["score"] if quiz_results else None
    total = quiz_results["total"] if quiz_results else None

    with st.spinner("QuizMaster AI is thinking..."):
        agent_reply = quiz_agent(
            cleaned,
            score=score,
            total=total,
            quiz_results=quiz_results,
            chat_history=prior_history,
            student_name=st.session_state.student_name,
        )

    st.session_state.chat_messages.append({"role": "assistant", "content": agent_reply})


initialize_session_state()


# -----------------------------
# 4. Shared Frontend Component: QuizMaster AI Agent
# -----------------------------
def render_quizmaster_agent(quiz_results=None):
    """Render the OpenAI-powered QuizMaster AI Agent chat interface."""
    st.markdown("---")
    st.markdown(
        textwrap.dedent(
            """\
            <div class="agent-header">
                <h3>🤖 QuizMaster AI Agent</h3>
                <p>Powered by OpenAI — ask Python questions, get code examples, practice MCQs, and score feedback.</p>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    api_ready = is_api_key_configured()
    if api_ready:
        api_badge = f'<span class="agent-badge badge-ok">🟢 OpenAI Ready ({html.escape(get_openai_model())})</span>'
    else:
        api_badge = '<span class="agent-badge badge-warn">⚠️ Add OPENAI_API_KEY in .streamlit/secrets.toml</span>'

    if quiz_results is not None:
        score_badge = (
            f'<span class="agent-badge">📊 Score connected: '
            f'{quiz_results["score"]} / {quiz_results["total"]} '
            f'({quiz_results["percentage"]:.0f}%)</span>'
        )
    else:
        score_badge = '<span class="agent-badge">💡 Study mode — ask any topic question</span>'

    st.markdown(f'<div class="status-row">{api_badge}{score_badge}</div>', unsafe_allow_html=True)

    # Quick-prompt buttons for common beginner questions
    st.caption("Quick prompts:")
    q_cols = st.columns(3)
    quick_buttons = [
        ("📌 Variables", "Explain Python variables with a simple code example.", "qm_var"),
        ("🔁 Loops", "Explain for and while loops in Python simply.", "qm_loop"),
        ("⚙️ Functions", "Explain Python functions with a beginner example.", "qm_func"),
        ("📋 Lists", "Explain Python lists with an example.", "qm_list"),
        ("❓ If Conditions", "Explain if/else statements in Python with an example.", "qm_if"),
        ("📝 Practice Q", "Give me 2 beginner Python practice questions with answers at the end.", "qm_practice"),
    ]
    for idx, (label, prompt, key) in enumerate(quick_buttons):
        with q_cols[idx % 3]:
            if st.button(label, key=key):
                ask_quizmaster(prompt, quiz_results=quiz_results)
                st.rerun()

    if quiz_results is not None:
        if st.button("📊 Analyze My Score & Weak Topics", key="qm_score"):
            ask_quizmaster(
                "Please analyze my quiz score, weak topics, and suggest what to improve next.",
                quiz_results=quiz_results,
            )
            st.rerun()

    # Chat history stored in st.session_state.chat_messages
    chat_container = st.container(height=340)
    with chat_container:
        for message in st.session_state.chat_messages:
            avatar = "🤖" if message["role"] == "assistant" else "🧑‍🎓"
            with st.chat_message(message["role"], avatar=avatar):
                st.markdown(message["content"])

    # Text input & Ask Agent button
    with st.form(key="quizmaster_chat_form", clear_on_submit=True):
        col_input, col_send = st.columns([3, 1])
        with col_input:
            student_question = st.text_input(
                "Ask QuizMaster AI Agent",
                placeholder="Ask any Python question, request examples, or ask about your score...",
                label_visibility="collapsed",
            )
        with col_send:
            ask_clicked = st.form_submit_button("Ask Agent")

        if ask_clicked:
            if student_question.strip():
                ask_quizmaster(student_question, quiz_results=quiz_results)
                st.rerun()
            else:
                st.warning("Please enter a Python question before clicking Ask Agent.")

    if st.button("🗑️ Clear Chat History", key="qm_clear"):
        st.session_state.chat_messages = [
            {"role": "assistant", "content": WELCOME_MESSAGE}
        ]
        st.rerun()


# -----------------------------
# 5. Home Page
# -----------------------------
if st.session_state.page == "home":
    st.markdown(
        textwrap.dedent(
            """\
            <div class="hero-card">
                <h1 class="hero-title">🎓 Online Quiz Application</h1>
                <p class="hero-subtitle">
                    Test your knowledge with 10 multiple-choice questions, get instant results,
                    and learn with the OpenAI-powered QuizMaster AI Agent!
                </p>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    st.markdown(
        textwrap.dedent(
            f"""\
            <div class="info-grid">
                <div class="info-box">
                    <div class="info-number">{TOTAL_QUESTIONS}</div>
                    <div class="info-label">Questions</div>
                </div>
                <div class="info-box">
                    <div class="info-number">4</div>
                    <div class="info-label">Options Each</div>
                </div>
                <div class="info-box">
                    <div class="info-number">{TOTAL_QUESTIONS}</div>
                    <div class="info-label">Total Marks</div>
                </div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    st.markdown(
        textwrap.dedent(
            """\
            <div class="card">
                <p class="card-title">📋 Instructions</p>
                <p class="card-text">
                    1. Enter your Student Name and USN below to get started.<br>
                    2. Answer all 10 multiple-choice questions (1 mark each).<br>
                    3. Click <b>Submit Quiz</b> to view your score, percentage, answer review,
                       weak topics, and AI-powered learning feedback.
                </p>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    student_name = st.text_input(
        "Student Name",
        value=st.session_state.student_name,
        placeholder="Enter your full name...",
    )
    student_usn = st.text_input(
        "USN (University Seat Number)",
        value=st.session_state.student_usn,
        placeholder="e.g., 1AB23CS001 (optional)",
    )

    if st.button("🚀 Start Quiz"):
        cleaned_name = student_name.strip()
        cleaned_usn = student_usn.strip().upper()
        if not cleaned_name:
            st.warning("Please enter your name before starting the quiz.")
        else:
            st.session_state.student_name = cleaned_name
            st.session_state.student_usn = cleaned_usn
            st.session_state.page = "quiz"
            st.rerun()

    render_quizmaster_agent()


# -----------------------------
# 6. Quiz Page
# -----------------------------
elif st.session_state.page == "quiz":
    safe_name = html.escape(st.session_state.student_name)
    usn_html = ""
    if st.session_state.student_usn:
        usn_html = f'<div class="usn-badge">USN: {html.escape(st.session_state.student_usn)}</div>'

    st.markdown(
        textwrap.dedent(
            f"""\
            <div class="quiz-banner">
                <h2>👋 Welcome, {safe_name}!</h2>
                <p>Select one option for each question, then click <b>Submit Quiz</b> at the bottom.</p>
                {usn_html}
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    answered_count = 0
    for index, item in enumerate(QUESTIONS):
        st.markdown(
            textwrap.dedent(
                f"""\
                <div class="question-box">
                    <span class="question-number">Question {index + 1} of {TOTAL_QUESTIONS}</span>
                    <p class="question-text">{html.escape(item["question"])}</p>
                </div>
                """
            ),
            unsafe_allow_html=True,
        )

        selected = st.radio(
            label=f"Choose an option for Question {index + 1}",
            options=item["options"],
            index=None,
            key=f"question_{index}",
            label_visibility="collapsed",
        )
        st.session_state.answers[index] = selected
        if selected is not None:
            answered_count += 1

    st.markdown("---")
    st.write(f"**Progress:** {answered_count} of {TOTAL_QUESTIONS} questions answered")
    st.progress(answered_count / TOTAL_QUESTIONS)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ Submit Quiz"):
            unanswered = [
                str(i + 1)
                for i in range(TOTAL_QUESTIONS)
                if st.session_state.answers.get(i) is None
            ]
            if unanswered:
                st.warning(
                    f"Please answer all questions before submitting. "
                    f"Missing question(s): {', '.join(unanswered)}."
                )
            else:
                # Calculate results once on submission and cache them
                st.session_state.quiz_results = evaluate_quiz(
                    QUESTIONS, st.session_state.answers
                )
                st.session_state.performance_feedback = ""
                st.session_state.generated_practice = ""
                st.session_state.analysis_announced = False
                st.session_state.balloons_shown = False
                st.session_state.page = "result"
                st.rerun()
    with col2:
        if st.button("🔄 Restart Quiz"):
            restart_quiz()
            st.rerun()

    render_quizmaster_agent()


# -----------------------------
# 7. Results Page
# -----------------------------
elif st.session_state.page == "result":
    # Ensure results exist even if reloaded unexpectedly
    if st.session_state.quiz_results is None:
        st.session_state.quiz_results = evaluate_quiz(
            QUESTIONS, st.session_state.answers
        )

    results = st.session_state.quiz_results
    score = results["score"]
    total = results["total"]
    wrong_count = results["wrong_count"]
    percentage = results["percentage"]

    # Request personalized OpenAI performance analysis once per quiz attempt
    if not st.session_state.performance_feedback:
        with st.spinner("Analyzing your quiz performance with QuizMaster AI..."):
            st.session_state.performance_feedback = analyze_performance(
                score,
                total,
                quiz_results=results,
                student_name=st.session_state.student_name,
            )

    if not st.session_state.analysis_announced:
        st.session_state.chat_messages.append(
            {
                "role": "assistant",
                "content": st.session_state.performance_feedback,
            }
        )
        st.session_state.analysis_announced = True

    if percentage >= 80:
        feedback_line = "🌟 Excellent work! You really know your stuff!"
        if not st.session_state.balloons_shown:
            st.balloons()
            st.session_state.balloons_shown = True
    elif percentage >= 50:
        feedback_line = "👍 Good job! Keep learning to get an even higher score!"
    else:
        feedback_line = "💪 Nice try! Review the answers below and try again!"

    safe_name = html.escape(st.session_state.student_name)
    usn_line = ""
    if st.session_state.student_usn:
        usn_line = f"<p>USN: <b>{html.escape(st.session_state.student_usn)}</b></p>"

    st.markdown(
        textwrap.dedent(
            f"""\
            <div class="result-hero">
                <h1>🎉 Quiz Completed!</h1>
                <p>Great effort, <b>{safe_name}</b> — {feedback_line}</p>
                {usn_line}
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    st.markdown(
        textwrap.dedent(
            f"""\
            <div class="info-grid">
                <div class="info-box">
                    <div class="info-number">{score} / {total}</div>
                    <div class="info-label">Total Marks</div>
                </div>
                <div class="info-box">
                    <div class="info-number">{percentage:.0f}%</div>
                    <div class="info-label">Percentage</div>
                </div>
                <div class="info-box">
                    <div class="info-number">{score} ✅ / {wrong_count} ❌</div>
                    <div class="info-label">Correct / Incorrect</div>
                </div>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    st.progress(score / total if total > 0 else 0.0)

    # Detailed answer review
    st.subheader("📝 Answer Review")
    for item in results["items"]:
        is_correct = item["is_correct"]
        card_class = "review-correct" if is_correct else "review-wrong"
        status_class = "status-correct" if is_correct else "status-wrong"
        status_text = "✅ Correct" if is_correct else "❌ Incorrect"

        safe_question = html.escape(item["question"])
        safe_user_answer = html.escape(str(item["user_answer"]))
        safe_correct_answer = html.escape(str(item["correct_answer"]))
        safe_topic = html.escape(item["topic"])

        if is_correct:
            details_html = (
                f'<p class="review-detail"><b>Your Answer:</b> {safe_user_answer}</p>'
            )
        else:
            details_html = (
                f'<p class="review-detail"><b>Your Answer:</b> {safe_user_answer}</p>'
                f'<p class="review-detail"><b>Correct Answer:</b> {safe_correct_answer}</p>'
            )

        st.markdown(
            textwrap.dedent(
                f"""\
                <div class="review-card {card_class}">
                    <div class="review-status {status_class}">
                        Question {item["number"]} • {safe_topic} • {status_text}
                    </div>
                    <p class="review-question">{safe_question}</p>
                    {details_html}
                </div>
                """
            ),
            unsafe_allow_html=True,
        )

    # Topic-wise performance breakdown (calculated deterministically in Python)
    st.markdown("---")
    st.subheader("📊 Topic-Wise Performance")
    for stat in results["topic_stats"]:
        badge_class = "pill-strong" if stat["percentage"] == 100 else "pill-weak"
        badge_text = "Strong ✅" if stat["percentage"] == 100 else "Needs Review 🎯"
        st.markdown(
            f"**{html.escape(stat['topic'])}** — {stat['correct']}/{stat['total']} ({stat['percentage']:.0f}%) "
            f'<span class="topic-pill {badge_class}">{badge_text}</span>',
            unsafe_allow_html=True,
        )
        st.progress(stat["percentage"] / 100)

    # Personalized learning recommendations powered by OpenAI
    st.subheader("🎯 Personalized AI Performance Analysis")
    with st.container(border=True):
        st.markdown(st.session_state.performance_feedback)

    # On-demand AI practice questions tailored to weak topics
    st.subheader("📝 AI Practice Questions")
    if st.button("✨ Generate AI Practice Questions", key="gen_practice_btn"):
        with st.spinner("Generating tailored practice questions..."):
            st.session_state.generated_practice = generate_practice_questions(
                weak_topics=results["weak_topics"],
                score=score,
                total=total,
            )
        st.rerun()

    if st.session_state.generated_practice:
        with st.container(border=True):
            st.markdown(st.session_state.generated_practice)

    # QuizMaster AI Agent chat interface with full quiz context
    render_quizmaster_agent(quiz_results=results)

    # Restart button
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Restart Quiz"):
        restart_quiz()
        st.rerun()
