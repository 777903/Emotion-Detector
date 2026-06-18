"""
Flask server for the Emotion Detector web application.

This module defines the Flask web server that exposes two routes:
- "/" renders the main index page.
- "/emotionDetector" accepts a GET request with a 'textToAnalyze' query
  parameter, runs emotion detection using the Watson NLP API, and returns
  a formatted result string or an error message for invalid input.
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/")
def render_index_page():
    """
    Render the main index page of the Emotion Detector application.

    Returns:
        str: Rendered HTML content of index.html.
    """
    return render_template("index.html")


@app.route("/emotionDetector")
def emotion_detector_route():
    """
    Handle GET requests to analyze text for emotions.

    Reads the 'textToAnalyze' query parameter, passes it to the emotion
    detector, and returns a formatted result string. If the dominant emotion
    is None (e.g., blank or invalid input), returns an error message.

    Returns:
        str: A formatted emotion analysis result string, or an error message
             if the input is invalid.
    """
    text_to_analyze = request.args.get("textToAnalyze", "")

    result = emotion_detector(text_to_analyze)

    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']}, "
        f"and 'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
