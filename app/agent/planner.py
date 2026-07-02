import re


def get_latest_user_message(messages):
    """
    Returns the latest user message from conversation history.
    """
    for message in reversed(messages):
        if message["role"] == "user":
            return message["content"]

    return ""


def detect_intent(messages):

    text = get_latest_user_message(messages).lower()

    # Comparison
    if any(word in text for word in ["compare", "difference", "vs", "versus"]):
        return "compare"

    # Refinement
    if any(word in text for word in ["actually", "instead", "also", "add", "remove"]):
        return "refine"

    # Vague requests -> clarify
    vague_requests = [
        "assessment",
        "test",
        "need assessment",
        "need a test",
        "recommend assessment",
        "recommend test"
    ]

    if text.strip() in vague_requests:
        return "clarify"

    # Recommendation
    hiring_keywords = [
        "hire",
        "hiring",
        "developer",
        "engineer",
        "manager",
        "leader",
        "executive",
        "sales",
        "java",
        "python",
        "role",
        "candidate"
    ]

    if any(word in text for word in hiring_keywords):
        return "recommend"

    return "clarify"