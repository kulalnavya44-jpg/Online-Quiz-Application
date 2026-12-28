# Online Quiz Application with QuizMaster AI Agent

A beginner-friendly, interactive **Online Quiz Application** built with **Python**, **Streamlit**, and basic **CSS**, upgraded with a real **OpenAI API-powered QuizMaster AI Agent**.

---

## Project Introduction

The Online Quiz Application lets students take a 10-question multiple-choice quiz, view instant scores, percentages, and answer reviews, and chat with **QuizMaster AI Agent**—an intelligent Python tutor powered by the official OpenAI Python SDK.

## Problem Statement

Traditional static quiz apps only display a final score without explaining mistakes, identifying weak topics, or helping students practice concepts interactively. Beginners benefit from immediate, plain-language explanations and personalized guidance tailored to their quiz results.

## Objectives

- Provide a simple, attractive, and responsive online quiz platform for students.
- Capture student details (**Student Name** and **USN**), verify answers, and compute marks and percentages automatically.
- Integrate a real **OpenAI API** tutor (**QuizMaster AI Agent**) to explain concepts, provide code examples, and generate practice questions.
- Identify weak topics from incorrect answers and deliver personalized learning feedback after submission.
- Keep API credentials strictly private using Streamlit secrets and `.gitignore`.

## Features

- **Home Page**: Responsive hero banner, quiz summary cards, instructions, **Student Name** input, optional **USN** input, and **Start Quiz** button.
- **Quiz Page**: 10 multiple-choice questions (4 options each), live progress bar, unanswered-question validation, **Submit Quiz**, and **Restart Quiz**.
- **Results Page**: Automatic score and percentage calculation, color-coded **Answer Review** (correct vs. incorrect), and **Topic-Wise Performance** progress bars.
- **QuizMaster AI Agent**:
  - Answers student questions intelligently in simple language with Python code examples.
  - Provides quick-topic prompt buttons (`Variables`, `Loops`, `Functions`, `Lists`, `If Conditions`, `Practice Q`, and `Analyze My Score & Weak Topics`).
  - Generates tailored **AI Practice Questions** based on weak topics.
  - Analyzes quiz scores, highlights weak topics from incorrect answers, and gives personalized learning feedback.
  - Stores chat history in `st.session_state` with a **Clear Chat History** button.
- **Secure Error Handling**: Gracefully handles missing/placeholder API keys, invalid keys, rate limits, timeouts, network errors, and API errors without crashing or exposing secrets.
- **Restart Quiz**: Cleanly resets student details, answers, score cache, AI feedback, and chat history.

## Frontend Technologies

- **Streamlit** (`st.set_page_config`, `st.radio`, `st.text_input`, `st.form`, `st.chat_message`, `st.progress`, `st.session_state`, `st.spinner`)
- **Basic CSS** embedded in `app.py` for gradient cards, responsive layout, status badges, and readable chat styling

## Backend Technologies

- **Python 3**
- **Official OpenAI Python SDK** (`openai>=1.66.0`, Responses API)
- **Streamlit Secrets** (`.streamlit/secrets.toml`) for secure API key storage
- Local quiz evaluation and topic-accuracy logic (`evaluate_quiz` and `extract_weak_topics`)

## AI Agent Explanation

`ai_assistant.py` implements the **QuizMaster AI Agent** using the official OpenAI SDK:

- **`get_openai_api_key()` / `get_openai_model()` / `is_api_key_configured()`**: Safely read credentials from `st.secrets` without hardcoding or leaking keys. Defaults to `gpt-6-luna` (overridable via `OPENAI_MODEL` in `.streamlit/secrets.toml`).
- **`extract_weak_topics(quiz_results)`**: Computes per-topic accuracy and sorts weak topics from lowest to highest.
- **`quiz_agent(...)`**: Sends student questions along with recent chat history, score, and missed questions to OpenAI's Responses API for context-aware tutoring.
- **`analyze_performance(...)`**: Generates personalized learning feedback covering score summary, weak topics, improvement suggestions, and motivation (falls back to an honest local score summary if the API is unconfigured or unreachable).
- **`generate_practice_questions(...)`**: Generates 3 tailored multiple-choice practice questions with an answer key targeting the student's weak topics.

## Project Architecture

```text
Online_Quiz_Application/
├── .streamlit/
│   └── secrets.toml      # Private OpenAI API key (excluded from Git)
├── .gitignore            # Excludes secrets.toml, __pycache__, *.pyc
├── app.py                # Streamlit frontend UI + quiz backend logic
├── ai_assistant.py       # OpenAI SDK integration + QuizMaster AI Agent
├── requirements.txt      # Python dependencies (streamlit, openai)
└── README.md             # Project documentation
```

## Installation Instructions

1. **Clone the repository**

   ```bash
   git clone https://github.com/kulalnavya44-jpg/Online-Quiz-Application.git
   cd Online-Quiz-Application
   ```

2. **Install required packages**

   ```bash
   pip install -r requirements.txt
   ```

## API Key Configuration

1. Open `.streamlit/secrets.toml` (already created locally and excluded by `.gitignore`).
2. Replace the placeholder with your real OpenAI API key:

   ```toml
   OPENAI_API_KEY = "sk-your-real-openai-api-key"
   # Optional: override the default model (defaults to "gpt-6-luna")
   # OPENAI_MODEL = "gpt-6-luna"
   ```

3. **Never commit or share `.streamlit/secrets.toml`**—it is excluded in `.gitignore`.
   For Streamlit Community Cloud deployment, paste the same key in your app's **Settings → Secrets** panel.

## Run Instructions

```bash
streamlit run app.py
```

Open the local URL shown in the terminal (usually `http://localhost:8501`).
