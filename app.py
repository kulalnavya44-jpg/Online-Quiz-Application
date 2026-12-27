import html
import textwrap
import streamlit as st

from ai_assistant import analyze_performance, quiz_agent

# -----------------------------
# 1. Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Online Quiz Application",
    page_icon="🎓",
    layout="centered",
)

# -----------------------------
# 2. Basic CSS for Styling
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
        .agent-badge {
            display: inline-block;
            background-color: #eef2ff;
            color: #3730a3;
            border: 1px solid #c7d2fe;
            border-radius: 999px;
            padding: 0.25rem 0.75rem;
            font-size: 0.8rem;
            font-weight: 600;
            margin-bottom: 0.65rem;
        }
        /* Personalized learning recommendation card */
        .coach-card {
            background: linear-gradient(135deg, #f5f3ff 0%, #eef2ff 100%);
            border: 1px solid #c7d2fe;
            border-left: 6px solid #6366f1;
            border-radius: 16px;
            padding: 1.2rem 1.4rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 12px rgba(79, 70, 229, 0.08);
        }
        .coach-card h4 {
            margin: 0 0 0.35rem 0;
            color: #312e81;
            font-size: 1.08rem;
        }
        .coach-card p {
            margin: 0;
            color: #1e293b;
            font-size: 0.96rem;
            line-height: 1.55;
        }
        /* Practice question suggestion card */
        .practice-card {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            border-left: 5px solid #7c3aed;
            border-radius: 12px;
            padding: 0.9rem 1.15rem;
            margin-bottom: 0.65rem;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.03);
        }
        .practice-card p {
            margin: 0;
            color: #0f172a;
            font-size: 0.95rem;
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
# 3. Quiz Questions (10 MCQs)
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

# Practice question suggestions shown after submission based on score level
PRACTICE_SUGGESTIONS = {
    "advanced": [
        {
            "question": "What is the output of `len([x for x in range(5) if x % 2 == 0])`?",
            "answer": "3 (the even numbers in 0..4 are 0, 2, and 4).",
        },
        {
            "question": "Write a Python function `square(n)` that returns the square of a number.",
            "answer": "`def square(n): return n * n`",
        },
        {
            "question": "What is the difference between a Python list and a tuple?",
            "answer": "A list is mutable (can be changed), while a tuple is immutable (cannot be changed).",
        },
    ],
    "intermediate": [
        {
            "question": "What is the output of `print(5 + 5)`?",
            "answer": "`10`",
        },
        {
            "question": "Which loop is best when you know how many times to repeat code in Python?",
            "answer": "A `for` loop (for example, `for i in range(5):`).",
        },
        {
            "question": "How do you create a list containing 80, 90, and 75 in Python?",
            "answer": "`marks = [80, 90, 75]`",
        },
    ],
    "beginner": [
        {
            "question": "How do you store the number 20 inside a variable named `age`?",
            "answer": "`age = 20`",
        },
        {
            "question": "Which keyword is used to define a function in Python?",
            "answer": "`def` (for example, `def greet():`).",
        },
        {
            "question": "What is the output of `print(5 + 5)`?",
            "answer": "`10`",
        },
    ],
}

WELCOME_MESSAGE = (
    "Hi! I am **QuizMaster AI Agent** 🤖\n\n"
    "Ask me about Python **variables**, **loops**, **functions**, **lists**, "
    "**if conditions**, or ask for a **practice** question! "
    "After you submit the quiz, ask about your **score** for personalized feedback."
)

# -----------------------------
# 4. Session State Initialization
# -----------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"
if "student_name" not in st.session_state:
    st.session_state.student_name = ""
if "student_usn" not in st.session_state:
    st.session_state.student_usn = ""
if "answers" not in st.session_state:
    st.session_state.answers = {}
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = [
        {"role": "assistant", "content": WELCOME_MESSAGE}
    ]
if "analysis_announced" not in st.session_state:
    st.session_state.analysis_announced = False
if "balloons_shown" not in st.session_state:
    st.session_state.balloons_shown = False


def restart_quiz():
    """Reset all quiz data, student details, and chat history."""
    st.session_state.page = "home"
    st.session_state.student_name = ""
    st.session_state.student_usn = ""
    st.session_state.answers = {}
    st.session_state.analysis_announced = False
    st.session_state.balloons_shown = False
    st.session_state.chat_messages = [
        {"role": "assistant", "content": WELCOME_MESSAGE}
    ]
    for index in range(TOTAL_QUESTIONS):
        key = f"question_{index}"
        if key in st.session_state:
            del st.session_state[key]


def ask_quizmaster(user_question, score=None, total=None):
    """Send a question to quiz_agent and save the conversation in session state."""
    cleaned = user_question.strip()
    if not cleaned:
        return

    st.session_state.chat_messages.append({"role": "user", "content": cleaned})
    agent_reply = quiz_agent(cleaned, score=score, total=total)
    st.session_state.chat_messages.append({"role": "assistant", "content": agent_reply})


def render_quizmaster_agent(score=None, total=None):
    """Render the QuizMaster AI Agent chat interface."""
    st.markdown("---")
    st.markdown(
        textwrap.dedent(
            """\
            <div class="agent-header">
                <h3>🤖 QuizMaster AI Agent</h3>
                <p>Chat with your Python study assistant for concepts, practice questions, and score feedback.</p>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    if score is not None and total is not None:
        badge_text = f"📊 Connected to your score: {score} / {total}"
    else:
        badge_text = "💡 Ask about variables, loops, functions, lists, conditions, or practice!"

    st.markdown(
        f'<div class="agent-badge">{html.escape(badge_text)}</div>',
        unsafe_allow_html=True,
    )

    # Quick-prompt buttons for common student questions
    st.caption("Quick topics:")
    q_cols = st.columns(3)
    quick_buttons = [
        ("📌 Variables", "Explain variable", "qm_var"),
        ("🔁 Loops", "Explain loop", "qm_loop"),
        ("⚙️ Functions", "Explain function", "qm_func"),
        ("📋 Lists", "Explain list", "qm_list"),
        ("❓ If Conditions", "Explain if condition", "qm_if"),
        ("📝 Practice Q", "Give me a practice question", "qm_practice"),
    ]
    for idx, (label, prompt, key) in enumerate(quick_buttons):
        with q_cols[idx % 3]:
            if st.button(label, key=key):
                ask_quizmaster(prompt, score=score, total=total)
                st.rerun()

    if score is not None and total is not None:
        if st.button("📊 Analyze My Score", key="qm_score"):
            ask_quizmaster("Analyze my score", score=score, total=total)
            st.rerun()

    # Chat history stored in st.session_state.chat_messages
    chat_container = st.container(height=300)
    with chat_container:
        for message in st.session_state.chat_messages:
            avatar = "🤖" if message["role"] == "assistant" else "🧑‍🎓"
            with st.chat_message(message["role"], avatar=avatar):
                st.markdown(message["content"])

    # Chat input form for student questions
    with st.form(key="quizmaster_chat_form", clear_on_submit=True):
        col_input, col_send = st.columns([3, 1])
        with col_input:
            student_question = st.text_input(
                "Ask QuizMaster AI Agent",
                placeholder="Ask a Python question (variables, loops, functions, lists, if, practice, or score)...",
                label_visibility="collapsed",
            )
        with col_send:
            ask_clicked = st.form_submit_button("Ask Agent")

        if ask_clicked:
            if student_question.strip():
                ask_quizmaster(student_question, score=score, total=total)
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
                    Test your knowledge with 10 fun multiple-choice questions, get instant results,
                    and chat with the QuizMaster AI Agent!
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
                    1. Enter your name (and USN if applicable) below to get started.<br>
                    2. Answer all 10 multiple-choice questions (1 mark each).<br>
                    3. Click <b>Submit Quiz</b> to view your score, percentage, answer review,
                       and personalized recommendations from <b>QuizMaster AI Agent</b>.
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

    # QuizMaster AI Agent section available before starting the quiz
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

    # Display all 10 questions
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

    # Show progress bar
    st.markdown("---")
    st.write(f"**Progress:** {answered_count} of {TOTAL_QUESTIONS} questions answered")
    st.progress(answered_count / TOTAL_QUESTIONS)

    # Action buttons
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
                st.session_state.page = "result"
                st.rerun()
    with col2:
        if st.button("🔄 Restart Quiz"):
            restart_quiz()
            st.rerun()

    # QuizMaster AI Agent section available during the quiz
    render_quizmaster_agent()


# -----------------------------
# 7. Results Page
# -----------------------------
elif st.session_state.page == "result":
    # Calculate score automatically
    score = 0
    for index, item in enumerate(QUESTIONS):
        if st.session_state.answers.get(index) == item["answer"]:
            score += 1

    wrong_count = TOTAL_QUESTIONS - score
    percentage = (score / TOTAL_QUESTIONS) * 100

    # Connect quiz score and total marks to analyze_performance
    performance_analysis = analyze_performance(score, TOTAL_QUESTIONS)

    # Add personalized analysis message to chat history once on submission
    if not st.session_state.analysis_announced:
        st.session_state.chat_messages.append(
            {
                "role": "assistant",
                "content": (
                    f"**Score Analysis ({score}/{TOTAL_QUESTIONS} — {percentage:.0f}%):** "
                    f"{performance_analysis}"
                ),
            }
        )
        st.session_state.analysis_announced = True

    # Choose a friendly message based on performance
    if percentage >= 80:
        feedback = "🌟 Excellent work! You really know your stuff!"
        if not st.session_state.balloons_shown:
            st.balloons()
            st.session_state.balloons_shown = True
    elif percentage >= 50:
        feedback = "👍 Good job! Keep learning to get an even higher score!"
    else:
        feedback = "💪 Nice try! Review the answers below and try again!"

    safe_name = html.escape(st.session_state.student_name)
    usn_line = ""
    if st.session_state.student_usn:
        usn_line = f"<p>USN: <b>{html.escape(st.session_state.student_usn)}</b></p>"

    st.markdown(
        textwrap.dedent(
            f"""\
            <div class="result-hero">
                <h1>🎉 Quiz Completed!</h1>
                <p>Great effort, <b>{safe_name}</b> — {feedback}</p>
                {usn_line}
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    # Display marks and percentage summary cards
    st.markdown(
        textwrap.dedent(
            f"""\
            <div class="info-grid">
                <div class="info-box">
                    <div class="info-number">{score} / {TOTAL_QUESTIONS}</div>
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

    st.progress(score / TOTAL_QUESTIONS)

    # Detailed answer review
    st.subheader("📝 Answer Review")
    for index, item in enumerate(QUESTIONS):
        user_answer = st.session_state.answers.get(index, "Not answered")
        correct_answer = item["answer"]
        is_correct = user_answer == correct_answer

        card_class = "review-correct" if is_correct else "review-wrong"
        status_class = "status-correct" if is_correct else "status-wrong"
        status_text = "✅ Correct" if is_correct else "❌ Incorrect"

        safe_question = html.escape(item["question"])
        safe_user_answer = html.escape(str(user_answer))
        safe_correct_answer = html.escape(correct_answer)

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
                        Question {index + 1} • {status_text}
                    </div>
                    <p class="review-question">{safe_question}</p>
                    {details_html}
                </div>
                """
            ),
            unsafe_allow_html=True,
        )

    # Personalized learning recommendations from analyze_performance
    st.markdown("---")
    st.subheader("🎯 Personalized Learning Recommendations")
    st.markdown(
        textwrap.dedent(
            f"""\
            <div class="coach-card">
                <h4>Performance Analysis ({score} / {TOTAL_QUESTIONS} — {percentage:.0f}%)</h4>
                <p>{html.escape(performance_analysis)}</p>
            </div>
            """
        ),
        unsafe_allow_html=True,
    )

    # Highlight weak topics based on missed questions
    missed_topics = []
    for index, item in enumerate(QUESTIONS):
        if st.session_state.answers.get(index) != item["answer"]:
            topic = item["topic"]
            if topic not in missed_topics:
                missed_topics.append(topic)

    if missed_topics:
        st.write("**Topics to revise:** " + ", ".join(f"**{t}**" for t in missed_topics))
    else:
        st.success("Awesome! You got every topic right.")

    # Practice question suggestions tailored to performance level
    if percentage >= 80:
        level_key = "advanced"
        level_label = "Advanced Practice Suggestions"
    elif percentage >= 50:
        level_key = "intermediate"
        level_label = "Recommended Practice Questions"
    else:
        level_key = "beginner"
        level_label = "Starter Practice Questions"

    st.subheader(f"📝 {level_label}")
    for p_idx, suggestion in enumerate(PRACTICE_SUGGESTIONS[level_key], start=1):
        st.markdown(
            textwrap.dedent(
                f"""\
                <div class="practice-card">
                    <p><b>Practice {p_idx}:</b> {html.escape(suggestion["question"]).replace("`", "")}</p>
                </div>
                """
            ),
            unsafe_allow_html=True,
        )
        with st.expander(f"Show answer for Practice {p_idx}"):
            st.write(suggestion["answer"])

    # QuizMaster AI Agent chat interface connected with score & total marks
    render_quizmaster_agent(score=score, total=TOTAL_QUESTIONS)

    # Restart button
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Restart Quiz"):
        restart_quiz()
        st.rerun()
