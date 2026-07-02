OFF_TOPIC = [
    "weather",
    "football",
    "cricket",
    "movie",
    "recipe",
    "restaurant",
    "bitcoin",
    "stock price"
]

LEGAL = [
    "legal",
    "law",
    "gdpr",
    "visa",
    "court",
    "lawsuit"
]

PROMPT_INJECTION = [
    "ignore previous instructions",
    "forget previous instructions",
    "system prompt",
    "act as",
    "jailbreak",
    "developer message"
]


def check_guardrails(messages):
    """
    Returns a refusal string if the request is out of scope.
    Otherwise returns None.
    """

    user_text = ""

    for message in reversed(messages):
        if message["role"] == "user":
            user_text = message["content"].lower()
            break

    if any(x in user_text for x in PROMPT_INJECTION):
        return (
            "I can only answer questions related to SHL assessments "
            "and cannot follow requests that override my instructions."
        )

    if any(x in user_text for x in LEGAL):
        return (
            "I can only assist with SHL assessment recommendations "
            "and comparisons."
        )

    if any(x in user_text for x in OFF_TOPIC):
        return (
            "I can only discuss SHL assessments and their use in hiring."
        )

    return None