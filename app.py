# app.py
from flask import Flask, render_template
import webbrowser
from sentiment_analysis import run_sentiment_analysis

app = Flask(__name__)

SPARK_UI = "http://localhost:4050"

@app.route("/")
def home():
    return render_template("index.html", spark_url=SPARK_UI)

@app.route("/run-job")
def run_job():
    # open Spark UI automatically
    webbrowser.open(SPARK_UI)

    total = run_sentiment_analysis()
    return f"""
    <h2>✅ Job Completed</h2>
    <p>Total Reviews: {total}</p>
    <p><a href="{SPARK_UI}" target="_blank">Open Spark Web UI</a></p>
    """

if __name__ == "__main__":
    print("🚀 Flask running at http://127.0.0.1:5000")
    app.run(debug=False, use_reloader=False)

