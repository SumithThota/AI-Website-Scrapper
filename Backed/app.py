from flask import Flask, render_template, request, jsonify
from summarizer import summarizefun

app = Flask(__name__,template_folder='../frontend')
# output=""
@app.route("/")
def index():
    return render_template('index.html')


@app.route("/process", methods=["POST"])
def process():
    data = request.get_json()
    output = data.get("username", "")
    summary = summarizefun(weburl=output)
    return str(summary)

if __name__ == "__main__":
    app.run(debug=True)
