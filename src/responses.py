#mapping emotion => text 


RESPONSES = {
    "happy": "I'm glad you're feeling good! 😊",
    "sad": "I'm here with you. Want to tell me more?",
    "angry": "I hear your frustration. Let's take a breath together.",
    "neutral": "I'm listening."
}

def get_response(emotion: str) -> str:
    """
    Return a text response based on the detected emotion.
    """
    return RESPONSES.get(emotion, "I'm here.")
