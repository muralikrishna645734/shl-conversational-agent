from app.retrieval.search import search
from app.catalog.lookup import find_assessments
from app.agent.llm import ask_llm
from app.agent.prompts import SYSTEM_PROMPT


def compare_assessments(user_query: str):
    """
    Compare SHL assessments using retrieved catalog information only.
    """

    # First try exact catalog lookup
    docs = find_assessments(user_query)

    # Fallback to semantic search if exact lookup fails
    if len(docs) < 2:
        docs = search(user_query, top_k=2)

    if len(docs) < 2:
        return "I couldn't find two SHL assessments to compare.", []

    catalog = ""

    for doc in docs:
        catalog += f"""
Assessment:
{doc['name']}

URL:
{doc['url']}

Description:
{doc['text']}

---------------------
"""

    prompt = f"""
{SYSTEM_PROMPT}

The user asked:

{user_query}

Using ONLY the assessment information below, compare the two assessments.

Retrieved assessments:

{catalog}

Compare the assessments under these headings:

1. Purpose
2. Skills Measured
3. Recommended Use Cases
4. Key Differences

Only use the supplied catalog information.
Do NOT invent facts.
If some information is unavailable, explicitly state that the catalog does not specify it.
"""

    reply = ask_llm(prompt)

    return reply, docs