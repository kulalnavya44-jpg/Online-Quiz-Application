# Online Quiz Application

A simple, beginner-friendly **Online Quiz Application** built with **Python**, **Streamlit**, and basic **CSS**, connected to the **QuizMaster AI Agent** (`ai_assistant.py`).

## Features

- Home page with **Student Name** and optional **USN** input
- 10 multiple-choice questions with 4 options each and progress bar
- Automatic score, total marks, percentage calculation, and answer review
- **Restart Quiz** button that resets quiz answers, student details, and chat history
- **🤖 QuizMaster AI Agent** powered by `ai_assistant.py`:
  - Uses `quiz_agent(question, score, total)` via the **Ask Agent** button for student Q&A (`variable`, `loop`, `function`, `list`, `if`/`condition`, `practice`, `score`)
  - Uses `analyze_performance(score, total)` for personalized learning recommendations after submission
  - Displays practice question suggestions tailored to the student's score level
  - Stores chat history using `st.session_state`

## Project Structure

```
Online_Quiz_Application/
├── app.py
├── ai_assistant.py
├── requirements.txt
└── README.md
```

## How to Run Locally

1. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Start the Streamlit app**

   ```bash
   streamlit run app.py
   ```
