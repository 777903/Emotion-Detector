"""
EmotionDetection Package.

This package provides emotion detection functionality using the IBM Watson NLP API.
It exposes the emotion_detector function for analyzing text and returning emotion
scores for anger, disgust, fear, joy, and sadness, along with the dominant emotion.
"""

from .emotion_detection import emotion_detector
