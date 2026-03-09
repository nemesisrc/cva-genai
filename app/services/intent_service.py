def detect_intent(message: str):

    msg = message.lower()

    if "hello" in msg or "hi" in msg:
        return "greeting"

    if "weather" in msg:
        return "weather"

    if "bye" in msg:
        return "goodbye"

    return "general"