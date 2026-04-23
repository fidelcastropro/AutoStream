from src.graph import app

state = {
    "messages": [],
    "intent": "",
    "name": "",
    "email": "",
    "platform": "",
    "response": "",
    "lead_stage": ""
}

while True:
    user = input("User: ")
    state["messages"].append(user)

    state = app.invoke(state)

    print("Agent:", state["response"])