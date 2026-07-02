from app.agent.llm import ask_llm
from app.agent.prompts import SYSTEM_PROMPT
from app.retrieval.search import search


def generate_reply(context):

    query = []

    if context["role"]:
        query.append(context["role"])

    if context["experience"]:
        query.append(context["experience"])

    if context["technical"]:
        query.append("technical assessment")

    if context["personality"]:
        query.append("personality assessment")

    if context["leadership"]:
        query.append("leadership assessment")

    if context["communication"]:
        query.append("communication skills")

    search_query = " ".join(query)

    docs = search(search_query, top_k=5)

    catalog = ""

    for d in docs:

        catalog += f"""
Assessment:
{d["name"]}

URL:
{d["url"]}

Description:
{d["text"]}

-------------------------
"""

    prompt = f"""
{SYSTEM_PROMPT}

Conversation Context:

{context}

Retrieved SHL Assessments:

{catalog}

Recommend ONLY from the retrieved assessments.

If the conversation adds new requirements
(for example "also personality"),
keep all previous requirements and update the recommendations.

Only remove a requirement if the user explicitly says to.

Explain briefly why each assessment fits.

Never invent assessments.

Return a concise response.
"""

    reply = ask_llm(prompt)

    return reply, docs