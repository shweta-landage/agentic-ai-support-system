session_store = {}

def get_session(user_id="default"):
    if user_id not in session_store:
        session_store[user_id] = {}
    return session_store[user_id]