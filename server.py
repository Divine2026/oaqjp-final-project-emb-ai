"""
server.py

Flask web application that deploys the Emotion Detector.  A user enters text
in the browser and the application returns the detected dominant emotion.
Blank / invalid input is handled with an error message (status code 400).
"""

from flask import Flask, render_template, request, jsonify

from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/emotionDetector", methods=["POST"])
def emotion_detector_route():
    """Return the detected emotion for the submitted text."""
    text = request.form.get("textToAnalyze", "").strip()

    # Task 7: handle blank / invalid input.
    if not text:
        return (
            jsonify({"error": "Invalid text! Please try again!"}),
            400,
        )

    result = emotion_detector(text)
    response = (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, 'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, 'joy': {result['joy']}, "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )
    return jsonify({"emotion": response, **result})


@app.route("/")
def index():
    """Render the Emotion Detector front page."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
