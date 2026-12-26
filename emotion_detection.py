"""
emotion_detection.py

Emotion detection application using the Watson NLP library.
The emotion_detector() function analyzes a block of text and returns the
scores for the five emotions (anger, disgust, fear, joy, sadness) together
with the dominant emotion.
"""

import json
import requests

# Watson NLP emotion-detection service configuration.
WATSON_URL = "https://api.us-south.emotion Watson NLP emotion endpoint"
WATSON_HEADERS = {
    "Content-Type": "application/json",
    "Authorization": "Basic <base64(credentials)>",
}

EMOTIONS = ["anger", "disgust", "fear", "joy", "sadness"]


def emotion_detector(text_to_analyze):
    """Detect the emotion expressed in *text_to_analyze* using Watson NLP.

    Parameters
    ----------
    text_to_analyze : str
        The text whose emotion should be detected.

    Returns
    -------
    dict
        A dictionary with a key for each of the five emotions holding its
        score, plus a ``dominant_emotion`` key holding the emotion with the
        highest score.
    """
    payload = {"text": text_to_analyze}
    response = requests.post(
        WATSON_URL, data=json.dumps(payload), headers=WATSON_HEADERS
    )
    scores = response.json()["document_emotion_scores"]

    # Keep only the five required emotions and their scores.
    result = {emotion: round(scores.get(emotion, 0.0), 4) for emotion in EMOTIONS}

    # Determine the dominant emotion (highest score).
    result["dominant_emotion"] = max(EMOTIONS, key=lambda e: result[e])
    return result
