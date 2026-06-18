# Emotion Detector

## Description

Emotion Detector is a web application built with **Flask** and the **IBM Watson NLP API** that analyzes text and returns emotion scores for anger, disgust, fear, joy, and sadness — along with the dominant emotion. This project was developed as part of the IBM Skills Network final project curriculum.

---

## Technologies Used

| Technology       | Purpose                              |
|------------------|--------------------------------------|
| Python 3.11      | Core programming language            |
| Flask            | Web framework for the server         |
| IBM Watson NLP   | Emotion prediction via REST API      |
| Requests         | HTTP client for API calls            |
| Unittest         | Unit testing framework               |
| Pylint           | Static code analysis                 |

---

## Project Structure

```
Emotion-Detector/
│
├── README.md                    # Project documentation
├── server.py                    # Flask web server
├── test_emotion_detection.py    # Unit tests
│
├── EmotionDetection/
│   ├── __init__.py              # Package initializer
│   └── emotion_detection.py    # Core emotion detection logic
│
└── templates/
    └── index.html               # Web interface
```

---

## How to Run the App

1. **Install dependencies:**
   ```bash
   pip install flask requests
   ```

2. **Start the Flask server:**
   ```bash
   python3.11 server.py
   ```

3. **Open your browser and navigate to:**
   ```
   http://localhost:5000
   ```

4. **Enter text** in the textarea and click **Analyze** to see emotion scores.

---

## How to Run Tests

```bash
python3.11 -m unittest test_emotion_detection.py
```

### Expected Output

```
.....
----------------------------------------------------------------------
Ran 5 tests in X.XXXs

OK
```

---

## How to Run Pylint

```bash
pylint server.py
```

### Expected Output

```
--------------------------------------------------------------------
Your code has been rated at 10.00/10 (previous run: 10.00/10, +0.00)
```

You can also lint all Python files:

```bash
pylint server.py EmotionDetection/emotion_detection.py EmotionDetection/__init__.py test_emotion_detection.py
```

---

## API Endpoint Used

- **URL:** `https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict`
- **Method:** POST
- **Header:** `grpc-metadata-mm-model-id: emotion_aggregated-workflow_lang_en_stock`

---

## Expected Output Format

When the emotion detector is called in Python:

```python
from EmotionDetection.emotion_detection import emotion_detector

result = emotion_detector("I am glad this happened")
print(result)
```

**Sample Output:**
```python
{
    'anger': 0.006,
    'disgust': 0.002,
    'fear': 0.012,
    'joy': 0.947,
    'sadness': 0.033,
    'dominant_emotion': 'joy'
}
```

When accessed via the web interface or API:

```
For the given statement, the system response is 'anger': 0.006, 'disgust': 0.002,
'fear': 0.012, 'joy': 0.947, and 'sadness': 0.033. The dominant emotion is joy.
```

**Error case (blank input):**
```
Invalid text! Please try again!
```

---

## Sample Terminal Outputs

### Python Shell Test
```python
>>> from EmotionDetection.emotion_detection import emotion_detector
>>> emotion_detector("I am so happy today!")
{'anger': 0.006, 'disgust': 0.002, 'fear': 0.012, 'joy': 0.947, 'sadness': 0.033, 'dominant_emotion': 'joy'}
```

### Unit Test Run
```
python3.11 -m unittest test_emotion_detection.py
.....
----------------------------------------------------------------------
Ran 5 tests in 3.412s

OK
```

### Pylint Score
```
pylint server.py

--------------------------------------------------------------------
Your code has been rated at 10.00/10
```

---

## Author

IBM Skills Network — Python Project for AI Application Development
