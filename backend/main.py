from fastapi import FastAPI
from router.router import route
from memory.session import get_session
from utils.logs import log

# Import all agents
from agents.lost_sim_agent import lost_sim_agent
from agents.recharge_agent import recharge_agent
from agents.billing_agent import billing_agent
from agents.plan_agent import plan_agent
from agents.internet_agent import internet_agent
from agents.housekeeping_agent import housekeeping_agent
from agents.electrician_agent import electrician_agent
from agents.plumber_agent import plumber_agent
from agents.fallback_agent import fallback_agent
from agents.small_talk_agent import small_talk_agent

app = FastAPI()

@app.post("/chat")
def chat(payload: dict):
    query = payload["query"]
    session = get_session()

    tool = route(query)
    log(query, tool)

    if tool == "lost_sim":
        return {"response": lost_sim_agent(query, session)}

    if tool == "recharge":
        return {"response": recharge_agent(query)}

    if tool == "billing":
        return {"response": billing_agent(query)}

    if tool == "plan_details":
        return {"response": plan_agent(query)}

    if tool == "internet_issue":
        return {"response": internet_agent(query)}

    if tool == "housekeeping":
        return {"response": housekeeping_agent(query)}

    if tool == "electrician":
        return {"response": electrician_agent(query)}

    if tool == "plumber":
        return {"response": plumber_agent(query)}
    
    if tool == "small_talk":
        return {"response": small_talk_agent(query)}

    return {"response": fallback_agent(query)}