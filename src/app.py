from flask import Flask, render_template, request
from strengthcheck import check_strength
from breach_checker import check_breach

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        password = request.form["password"]

        # Check password strength
        strength, feedback = check_strength(password)

        # Check breach status
        breach = check_breach(password)

        result = {
            "strength": strength,
            "feedback": feedback,
            "breach": breach
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

