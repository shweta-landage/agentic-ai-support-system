def lost_sim_agent(query, session):
    if session.get("state") != "awaiting_number":
        session["state"] = "awaiting_number"
        return "Please provide your registered mobile number to block your SIM."

    else:
        number = session.get("temp_number", "Not given")
        session.clear()
        return f"Your SIM linked to {number} has been blocked successfully."