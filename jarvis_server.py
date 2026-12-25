from flask import Flask, jsonify, render_template, request

from project2 import get_answer

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("jarvis.html")


@app.route("/ask", methods=["POST"])
def ask():
    question = (request.get_json(silent=True) or {}).get("question", "").strip()
    if not question:
        return jsonify({"answer": "Kripya apna sawal bolein ya likhein."})

    answer = get_answer(question)
    if answer == "bye":
        answer = "Alvida! Aapka din shubh ho."

    return jsonify({"question": question, "answer": answer})


if __name__ == "__main__":
    print("Jarvis open karne ke liye: http://127.0.0.1:5000")
    app.run(debug=False, host="127.0.0.1", port=5000)
