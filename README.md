# Online Quiz Application

A simple, beginner-friendly **Online Quiz Application** built with **Python**, **Streamlit**, and basic **CSS**.

## Features

- Clean, attractive, and responsive home page with student name input
- 10 multiple-choice questions with 4 options each
- Progress bar showing how many questions are answered
- Automatic score, total marks, and percentage calculation
- Detailed review showing correct and incorrect answers after submission
- **Restart Quiz** button to retake the quiz anytime

## Project Structure

```
Online_Quiz_Application/
├── app.py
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

3. **Open in your browser**

   Streamlit will open the app automatically (usually at `http://localhost:8501`).

## How It Works

- **`st.session_state`** tracks the current page (`home`, `quiz`, or `result`), the student's name, and selected answers.
- **`st.radio`** displays the 4 options for each question.
- **Basic CSS** inside `app.py` styles the hero banner, cards, buttons, answer review boxes, and mobile responsiveness.
