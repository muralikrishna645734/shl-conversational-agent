from app.agent.context import extract_context
from app.agent.clarifier import get_clarification_question
from app.agent.recommender import generate_reply
from app.agent.comparison import compare_assessments
from app.agent.planner import detect_intent


def handle_chat(messages):
    """
    Main orchestration logic for the SHL conversational agent.
    """

    # Detect user intent
    intent = detect_intent(messages)

    # -----------------------------
    # COMPARE
    # -----------------------------
    if intent == "compare":

        user_query = ""

        for message in reversed(messages):
            if message["role"] == "user":
                user_query = message["content"]
                break

        reply, docs = compare_assessments(user_query)

        recommendations = []

        for item in docs:
            recommendations.append({
                "name": item["name"],
                "url": item["url"],
                "test_type": ", ".join(item["test_type"])
            })

        return {
            "reply": reply,
            "recommendations": recommendations,
            "end_of_conversation": False
        }

    # -----------------------------
    # RECOMMEND / REFINE
    # -----------------------------

    context = extract_context(messages)

    question = get_clarification_question(context)

    if question:
        return {
            "reply": question,
            "recommendations": [],
            "end_of_conversation": False
        }

    reply, docs = generate_reply(context)

    recommendations = []

    for item in docs:
        recommendations.append({
            "name": item["name"],
            "url": item["url"],
            "test_type": ", ".join(item["test_type"])
        })

    return {
        "reply": reply,
        "recommendations": recommendations,
        "end_of_conversation": False
    }