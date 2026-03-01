import json
from llm.llm_client import client

def route(query):

    # ---- Small Talk First ----
    small_talk_keywords = [
        "ok", "okay", "thanks", "thank you",
        "bye", "haan", "hmm", "hmmm",
        "thik hai", "theek hai", "nice", "good"
    ]

    if any(word in query.lower() for word in small_talk_keywords):
        return "small_talk"

    # ---- Otherwise use LLM routing ----
    prompt = f"""
You are a routing AI. Classify the user's message into ONE category:

- lost_sim
- recharge
- billing
- plan_details
- internet_issue
- housekeeping
- electrician
- plumber
- small_talk
- unknown

Return ONLY JSON:
{{"tool": "<category>"}}

User: "{query}"
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    content = response.choices[0].message.content.strip()

    try:
        data = json.loads(content)
        return data.get("tool", "unknown")
    except:
        print("DEBUG LLM REPLY:", content)
        return "unknown"