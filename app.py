import logging

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from service import answer_question

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger("faq")

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


def respond(question, language="en"):
    """Answer the question and log basic information."""
    result = answer_question(question, language)

    log.info(
        "mode=%s source=%s length=%d",
        result["mode"],
        result["source"] or "-",
        len(question),
    )

    return result


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    language = "en"
    result = None

    if request.method == "POST":
        question = request.form.get("question", "")
        language = request.form.get("language", "en")

        if language not in ("en", "ta"):
            language = "en"

        result = respond(question, language)

    return render_template(
        "index.html",
        question=question,
        language=language,
        result=result,
    )


@app.post("/api/ask")
def api_ask():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        data = {}

    question = str(data.get("question", ""))
    language = data.get("language", "en")

    if language not in ("en", "ta"):
        language = "en"

    result = respond(question, language)

    return jsonify(result), 200 if result["ok"] else 400


@app.get("/about")
def about():
    return "<h1>About</h1><p>Built by Vijayashree R.</p>"


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(debug=True)