import re


def extract_context(messages):
    """
    Extract hiring context from the full conversation.
    """

    conversation = " ".join(
        message["content"]
        for message in messages
        if message["role"] == "user"
    ).lower()

    context = {
        "role": None,
        "experience": None,
        "purpose": None,
        "technical": False,
        "personality": False,
        "leadership": False,
        "communication": False,
    }

    # --------------------------
    # Role detection
    # --------------------------

    roles = [
        "java developer",
        "python developer",
        ".net developer",
        "software engineer",
        "manager",
        "sales",
        "executive",
        "leader",
        "developer",
    ]

    for role in roles:
        if role in conversation:
            context["role"] = role
            break

    # --------------------------
    # Experience
    # --------------------------

    match = re.search(r"(\d+)\s*(year|years)", conversation)

    if match:
        context["experience"] = f"{match.group(1)} years"

    # --------------------------
    # Purpose
    # --------------------------

    if "selection" in conversation:
        context["purpose"] = "selection"

    elif "development" in conversation:
        context["purpose"] = "development"

    # --------------------------
    # Skills
    # --------------------------

    technical_words = [
        "technical",
        "java",
        "python",
        "developer",
        "engineer",
        ".net",
        "coding"
    ]

    personality_words = [
        "personality",
        "behaviour",
        "behavior",
        "opq"
    ]

    leadership_words = [
        "leadership",
        "leader",
        "executive",
        "director",
        "manager"
    ]

    communication_words = [
        "communication",
        "stakeholder",
        "client",
        "presentation"
    ]

    context["technical"] = any(word in conversation for word in technical_words)
    context["personality"] = any(word in conversation for word in personality_words)
    context["leadership"] = any(word in conversation for word in leadership_words)
    context["communication"] = any(word in conversation for word in communication_words)

    return context