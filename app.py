import html
import textwrap
import streamlit as st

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
        /* Info cards row on home page */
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
            margin: 0;
            font-size: 1.05rem;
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
        .stButton > button {
            background-color: #4f46e5;
            color: #ffffff;
            border: none;
            border-radius: 12px;
            padding: 0.65rem 1.4rem;
            font-size: 1rem;
            font-weight: 600;
            width: 100%;
            transition: background-color 0.2s ease, transform 0.1s ease;
            box-shadow: 0 4px 12px rgba(79, 70, 229, 0.2);
        }
        .stButton > button:hover {
            background-color: #4338ca;
            color: #ffffff;
            transform: translateY(-1px);
        }
        .stButton > button p {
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
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Jupiter", "Mars", "Saturn"],
        "answer": "Mars",
    },
    {
        "question": "What is the capital city of France?",
        "options": ["Rome", "Berlin", "Madrid", "Paris"],
        "answer": "Paris",
    },
    {
        "question": "Which data type stores True or False values in Python?",
        "options": ["int", "str", "bool", "float"],
        "answer": "bool",
    },
    {
        "question": "How many continents are there on Earth?",
        "options": ["5", "6", "7", "8"],
        "answer": "7",
    },
    {
        "question": "Which symbol is used for a single-line comment in Python?",
        "options": ["//", "#", "/*", "--"],
        "answer": "#",
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
        "answer": "Pacific Ocean",
    },
    {
        "question": "Which CSS property is used to change the text color of an element?",
        "options": ["font-color", "color", "text-style", "background-color"],
        "answer": "color",
    },
    {
        "question": "What is the result of 8 × 7?",
        "options": ["54", "56", "58", "64"],
        "answer": "56",
    },
]

TOTAL_QUESTIONS = len(QUESTIONS)

# -----------------------------
# 4. Session State Initialization
# -----------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"
if "student_name" not in st.session_state:
    st.session_state.student_name = ""
if "answers" not in st.session_state:
    st.session_state.answers = {}


def restart_quiz():
    """Reset all quiz data and return to the home page."""
    st.session_state.page = "home"
    st.session_state.student_name = ""
    st.session_state.answers = {}
    for index in range(TOTAL_QUESTIONS):
        key = f"question_{index}"
        if key in st.session_state:
            del st.session_state[key]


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
                    Test your knowledge with 10 fun multiple-choice questions and get instant results!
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
                    1. Enter your name below to get started.<br>
                    2. Answer all 10 multiple-choice questions (1 mark each).<br>
                    3. Click <b>Submit Quiz</b> to view your score, percentage, and answer review.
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

    if st.button("🚀 Start Quiz"):
        cleaned_name = student_name.strip()
        if not cleaned_name:
            st.warning("Please enter your name before starting the quiz.")
        else:
            st.session_state.student_name = cleaned_name
            st.session_state.page = "quiz"
            st.rerun()


# -----------------------------
# 6. Quiz Page
# -----------------------------
elif st.session_state.page == "quiz":
    safe_name = html.escape(st.session_state.student_name)
    st.markdown(
        textwrap.dedent(
            f"""\
            <div class="quiz-banner">
                <h2>👋 Welcome, {safe_name}!</h2>
                <p>Select one option for each question, then click <b>Submit Quiz</b> at the bottom.</p>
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

    # Choose a friendly message based on performance
    if percentage >= 80:
        feedback = "🌟 Excellent work! You really know your stuff!"
        st.balloons()
    elif percentage >= 50:
        feedback = "👍 Good job! Keep learning to get an even higher score!"
    else:
        feedback = "💪 Nice try! Review the answers below and try again!"

    safe_name = html.escape(st.session_state.student_name)
    st.markdown(
        textwrap.dedent(
            f"""\
            <div class="result-hero">
                <h1>🎉 Quiz Completed!</h1>
                <p>Great effort, <b>{safe_name}</b> — {feedback}</p>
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

    # Restart button
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Restart Quiz"):
        restart_quiz()
        st.rerun()
