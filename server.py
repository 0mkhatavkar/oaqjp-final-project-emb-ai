"""Flask web server for the Emotion Detection application."""
from flask import Flask, render_template, request

from EmotionDetection import emotion_detector

app = Flask("Emotion Detection")


@app.route("/emotionDetector")
def detect_emotion():
    """Analyze the textToAnalyze query argument and describe the result."""
    result = emotion_detector(request.args.get("textToAnalyze"))

    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        "For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


@app.route("/")
def render_index_page():
    """Render the main page."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
