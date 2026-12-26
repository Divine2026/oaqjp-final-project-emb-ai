"""
test_emotion_detection.py

Unit tests for the emotion_detector() function.  The Watson NLP response is
stubbed so the tests run without network access or credentials.
"""

import unittest
from unittest.mock import patch, MagicMock

from EmotionDetection import emotion_detector


def _mock_scores(anger, disgust, fear, joy, sadness):
    response = MagicMock()
    response.json.return_value = {
        "document_emotion_scores": {
            "anger": anger,
            "disgust": disgust,
            "fear": fear,
            "joy": joy,
            "sadness": sadness,
        }
    }
    return response


class TestEmotionDetection(unittest.TestCase):

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_joy(self, mock_post):
        mock_post.return_value = _mock_scores(0.1, 0.1, 0.1, 0.6, 0.1)
        result = emotion_detector("I am so happy I am doing this")
        self.assertEqual(result["dominant_emotion"], "joy")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_anger(self, mock_post):
        mock_post.return_value = _mock_scores(0.6, 0.1, 0.1, 0.1, 0.1)
        result = emotion_detector("I hate working long hours")
        self.assertEqual(result["dominant_emotion"], "anger")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_all_five_emotions_present(self, mock_post):
        mock_post.return_value = _mock_scores(0.2, 0.2, 0.2, 0.2, 0.2)
        result = emotion_detector("I love this new technology.")
        for emotion in ["anger", "disgust", "fear", "joy", "sadness"]:
            self.assertIn(emotion, result)
        self.assertIn("dominant_emotion", result)

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_scores_are_rounded(self, mock_post):
        mock_post.return_value = _mock_scores(0.12345, 0.1, 0.1, 0.1, 0.1)
        result = emotion_detector("some text")
        self.assertEqual(result["anger"], 0.1235)


if __name__ == "__main__":
    unittest.main()
