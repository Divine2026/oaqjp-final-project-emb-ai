# Final project: Emotion Detector

This repository contains the **Final project** for the course
*Build & Deploy AI Applications with Python & Flask* (IBM Generative AI
Engineering Professional Certificate).

The project builds an **Emotion Detector** application that analyzes text and
returns the dominant emotion using the **Watson NLP** library, packages it as a
reusable Python package (`EmotionDetection`), covers it with **unit tests**, and
deploys it as a web application with **Flask**.

## Project name
Final project

## Repository structure
- `emotion_detection.py` - the `emotion_detector()` function (Watson NLP).
- `EmotionDetection/__init__.py` - makes the function importable as a package.
- `test_emotion_detection.py` - unit tests for the detector.
- `server.py` - Flask web application that serves the detector.
- `templates/` + `static/` - Flask front-end assets.

## Usage
```python
from EmotionDetection import emotion_detector
result = emotion_detector("I am so happy I am doing this")
print(result["dominant_emotion"])
```
