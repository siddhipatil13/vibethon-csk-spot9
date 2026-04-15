from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/learn')
def learn():
    return render_template('learn.html')

@app.route('/quiz')
def quiz():
    return render_template('quiz.html')

@app.route('/result', methods=['POST'])
def result():
    score = 0

    if request.form.get('q1') == 'a':
        score += 1
    if request.form.get('q2') == 'b':
        score += 1

    if score == 2:
        level = "Pro 🚀"
    elif score == 1:
        level = "Intermediate 👍"
    else:
        level = "Beginner 💡"

    return render_template('result.html', score=score, level=level)

@app.route('/spam', methods=['GET', 'POST'])
def spam():
    result = ""
    if request.method == 'POST':
        msg = request.form['message']

        if "offer" in msg.lower() or "free" in msg.lower() or "win" in msg.lower():
            result = "Spam Message 🚨"
        else:
            result = "Safe Message ✅"

    return render_template('spam.html', result=result)

@app.route('/chatbot', methods=['GET', 'POST'])
def chatbot():
    response = ""
    if request.method == 'POST':
        msg = request.form['message'].lower()

        if "ai" in msg:
            response = "AI means machines that can think and learn."
        elif "ml" in msg:
            response = "Machine Learning is a part of AI that learns from data."
        elif "hello" in msg:
            response = "Hey there! Ask me anything about AI 🤖"
        else:
            response = "Interesting question! AI is all about learning from data."

    return render_template('chatbot.html', response=response)

if __name__ == '__main__':
    app.run(debug=True)