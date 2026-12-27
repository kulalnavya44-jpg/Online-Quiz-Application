
def quiz_agent(question, score=None, total=None):
    """Rule-based Quiz Assistant Agent."""

    text = question.lower()

    # Understand the student's request
    if "variable" in text:
        return "A variable stores data in Python. Example: age = 20"

    elif "loop" in text:
        return "A loop repeats a block of code. Python has for and while loops."

    elif "function" in text:
        return "A function is a reusable block of code defined using def."

    elif "list" in text:
        return "A list stores multiple values. Example: marks = [80, 90, 75]"

    elif "if" in text or "condition" in text:
        return "An if statement executes code when a condition is True."

    elif "practice" in text:
        return "Practice: What is the output of print(5 + 5)?"

    elif "score" in text and score is not None:
        return analyze_performance(score, total)

    else:
        return (
            "I am your Python Quiz Assistant Agent. "
            "Ask me about variables, loops, functions, lists "
            "or conditional statements."
        )


def analyze_performance(score, total):
    """Analyze student performance and recommend learning."""

    if total is None or total <= 0:
        return "No quiz questions are available for analysis."

    percentage = (score / total) * 100

    if percentage >= 80:
        return (
            "Excellent performance! Keep learning Python "
            "and try advanced practice questions."
        )

    elif percentage >= 50:
        return (
            "Good effort! Revise Python basics and practise "
            "more questions."
        )

    else:
        return (
            "Keep practising! Start with variables, data types "
            "and basic Python programs."
        )
