"""
Emotion Detection Module.

This module provides the core logic for detecting emotions in text
using the IBM Watson NLP Emotion Predict API. It sends a POST request
to the Watson endpoint and returns a dictionary containing scores for
anger, disgust, fear, joy, and sadness, along with the dominant emotion.
"""

import json
import requests


def emotion_detector(text_to_analyze):
    """
    Detect emotions in the given text using the Watson NLP API.

    Sends a POST request to the IBM Watson NLP EmotionPredict endpoint
    and parses the response to extract emotion scores. Returns a dictionary
    with scores for anger, disgust, fear, joy, and sadness, along with
    the dominant emotion (the one with the highest score).

    If the input is blank or invalid (HTTP 400 response), all emotion scores
    and dominant_emotion are returned as None.

    Args:
        text_to_analyze (str): The text to analyze for emotions.

    Returns:
        dict: A dictionary with keys:
            - 'anger' (float or None): Anger emotion score.
            - 'disgust' (float or None): Disgust emotion score.
            - 'fear' (float or None): Fear emotion score.
            - 'joy' (float or None): Joy emotion score.
            - 'sadness' (float or None): Sadness emotion score.
            - 'dominant_emotion' (str or None): The emotion with the highest score.
    """
    url = (
        "https://sn-watson-emotion.labs.skills.network"
        "/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )

    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    payload = {
        "raw_document": {
            "text": text_to_analyze
        }
    }

    response = requests.post(url, headers=headers, json=payload, timeout=10)

    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None
        }

    response_data = json.loads(response.text)

    emotions = (
        response_data
        .get("emotionPredictions", [{}])[0]
        .get("emotion", {})
    )

    anger_score = emotions.get("anger", 0)
    disgust_score = emotions.get("disgust", 0)
    fear_score = emotions.get("fear", 0)
    joy_score = emotions.get("joy", 0)
    sadness_score = emotions.get("sadness", 0)

    emotion_scores = {
        "anger": anger_score,
        "disgust": disgust_score,
        "fear": fear_score,
        "joy": joy_score,
        "sadness": sadness_score
    }

    dominant_emotion = max(emotion_scores, key=emotion_scores.get)

    return {
        "anger": anger_score,
        "disgust": disgust_score,
        "fear": fear_score,
        "joy": joy_score,
        "sadness": sadness_score,
        "dominant_emotion": dominant_emotion
    }
