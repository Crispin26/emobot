#Emotion detection logic

from textblob import TextBlob

ANGRY_WORDS = {
    "angry", "mad", "furious", "rage", "annoyed", "irritated",
    "hate", "upset", "frustrated"
}

def detect_emotion(text: str) -> str:
    """
    Returns one of: 'happy', 'sad', 'angry', 'neutral'
    """
    cleaned = text.strip().lower()
    if not cleaned:
        return "neutral"

    if any(word in cleaned for word in ANGRY_WORDS):
        return "angry"

    polarity = TextBlob(cleaned).sentiment.polarity
    if polarity > 0.25:
        return "happy"
    elif polarity < -0.25:
        return "sad"
    else:
        return "neutral"
