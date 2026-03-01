def small_talk_agent(query):
    q = query.lower()

    if "bye" in q:
        return "👋 Bye! Take care."

    if "thank" in q:
        return "😊 You're welcome!"

    if "ok" in q or "okay" in q:
        return "👍 Okay!"

    if "haan" in q:
        return "🙂 Haan, theek hai."

    if "hmm" in q:
        return "🤔 Hmm, okay."

    return "😊 Okay!"