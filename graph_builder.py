from langgraph.graph import StateGraph, END
from agents.identity_agent import IdentityAgent

agent = IdentityAgent()
graph = StateGraph()

@graph.step()
def ask_dob_step(state):
    return {"message": agent.ask_dob(), "next": "ask_address_step"}

@graph.step()
def ask_address_step(state):
    return {"message": agent.ask_address(), "next": "verify_step"}

@graph.step()
def verify_step(state):
    dob = state.get("dob")
    address = state.get("address")
    return {"message": agent.verify(dob, address), "next": END}

graph.set_entry_point(ask_dob_step)
