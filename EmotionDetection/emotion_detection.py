"""Emotion detection using the Watson NLP library."""
import json

import requests

URL = (
    "https://sn-watson-emotion.labs.skills.network"
    "/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}

EMOTIONS = ("anger", "disgust", "fear", "joy", "sadness")


def emotion_detector(text_to_analyze):
    """Return the five emotion scores and the dominant emotion for the text.

    All values are None when the service rejects the text (status code 400),
    which is what happens for blank input.
    """
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(URL, json=payload, headers=HEADERS, timeout=10)

    if response.status_code == 400:
        return dict.fromkeys(EMOTIONS + ("dominant_emotion",))

    scores = json.loads(response.text)["emotionPredictions"][0]["emotion"]
    emotions = {name: scores[name] for name in EMOTIONS}
    emotions["dominant_emotion"] = max(emotions, key=emotions.get)
    return emotions
