from flask import Flask, request
import webbrowser

app = Flask(__name__)

# Quiz questions (data)
questions = [
    {
        "question": "What is the output of 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    {
        "question": "Which language is used with Flask?",
        "options": ["Java", "Python", "C++", "PHP"],
        "answer": "Python"
    },
    {
        "question": "HTML is used for?",
        "options": ["Styling", "Logic", "Structure", "Database"],
        "answer": "Structure"
    }
]

@app.route("/", methods=["GET", "POST"])
def quiz():
    score = 0
    result = ""

    if request.method == "POST":
        for i in range(len(questions)):
            user_answer = request.form.get(f"q{i}")
            if user_answer == questions[i]["answer"]:
                score += 1

        result = f"Your Score: {score} / {len(questions)}"

    html = """
    <html>
    <head>
        <title>Online Quiz Application</title>
    </head>
    <body>
        <h2>Online Quiz Application</h2>
        <form method="POST">
    """

    for i, q in enumerate(questions):
        html += f"<p><b>{i+1}. {q['question']}</b></p>"
        for opt in q["options"]:
            html += f"""
            <input type="radio" name="q{i}" value="{opt}" required> {opt}<br>
            """

    html += f"""
        <br>
        <input type="submit" value="Submit Quiz">
        </form>
        <h3>{result}</h3>
    </body>
    </html>
    """

    return html


if __name__ == "__main__":
    # auto open browser
    webbrowser.open("http://127.0.0.1:5000/")
    app.run(debug=True)
