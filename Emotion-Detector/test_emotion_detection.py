"""
Unit tests for the EmotionDetection package.

This module contains unit tests that verify the emotion_detector function
correctly identifies the dominant emotion for various text inputs by
calling the Watson NLP API and checking the returned dominant_emotion key.
"""

import unittest
from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Unit test class for the emotion_detector function."""

    def test_joy_emotion(self):
        """Test that 'I am glad this happened' returns joy as dominant emotion."""
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result["dominant_emotion"], "joy")

    def test_anger_emotion(self):
        """Test that 'I am really mad about this' returns anger as dominant emotion."""
        result = emotion_detector("I am really mad about this")
        self.assertEqual(result["dominant_emotion"], "anger")

    def test_disgust_emotion(self):
        """Test that 'I feel disgusted by this situation' returns disgust as dominant emotion."""
        result = emotion_detector("I feel disgusted by this situation")
        self.assertEqual(result["dominant_emotion"], "disgust")

    def test_fear_emotion(self):
        """Test that 'I am afraid of what might happen' returns fear as dominant emotion."""
        result = emotion_detector("I am afraid of what might happen")
        self.assertEqual(result["dominant_emotion"], "fear")

    def test_sadness_emotion(self):
        """Test that 'I am very sad today' returns sadness as dominant emotion."""
        result = emotion_detector("I am very sad today")
        self.assertEqual(result["dominant_emotion"], "sadness")


if __name__ == "__main__":
    unittest.main()
