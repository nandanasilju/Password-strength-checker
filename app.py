from flask import Flask, request, jsonify, render_template
import re

app = Flask(__name__)

# Home route
@app.route('/')
def index():
    return render_template('index.html')

# Password check route
@app.route('/check', methods=['POST'])
def check_password():
    password = request.form.get('password', '')

    feedback = []
    score = 0

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Lowercase check
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Uppercase check
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Digit check
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # Special character check
    if re.search(r'[!@#$%^&*()_+~]', password):
        score += 1
    else:
        feedback.append("Add at least one special character (!@#$%^&*()_+~).")

    # Determine verdict
    if score <= 2:
        verdict = "Weak"
    elif score == 3 or score == 4:
        verdict = "Medium"
    else:
        verdict = "Strong"

    return jsonify({"verdict": verdict, "feedback": feedback})

if __name__ == '__main__':
    app.run(debug=True)
