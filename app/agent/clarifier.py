def get_clarification_question(context):
    """
    Decide whether more information is needed before recommending.
    """

    if context["role"] is None:
        return "What role are you hiring for?"

    if context["experience"] is None:
        return "What experience level are you hiring for?"

    return None