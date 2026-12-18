import sys
from pathlib import Path
from flask import Flask, render_template, request, jsonify

# 1. Define root_dir first
root_dir = Path(__file__).resolve().parent.parent

# 2. Add root_dir to sys.path
sys.path.append(str(root_dir))
from summarizer import summarizefun

# 3. Use root_dir for the templates folder
app = Flask(__name__, template_folder=str(root_dir / "templates"))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    data = request.get_json(silent=True) or {}
    output = data.get("username", "")
    summary = summarizefun(weburl=output)
    return str(summary)

if __name__ == "__main__":
    app.run(debug=True)
