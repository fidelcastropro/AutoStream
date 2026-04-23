from src.brain import process_user_input
from src.tools import mock_lead_capture
import re

# =====================================================
# PLATFORM NORMALIZATION
# =====================================================
platform_map = {
    "youtube": ["youtube", "yt", "yt channel", "youtube channel"],
    "instagram": ["instagram", "insta", "ig"],
    "tiktok": ["tiktok", "tik tok"],
    "facebook": ["facebook", "fb"],
    "twitter": ["twitter", "x"],
    "linkedin": ["linkedin", "li"],
}

def normalize_platform(user_input):
    user_input = user_input.lower().strip()
    for standard, variations in platform_map.items():
        for v in variations:
            if v in user_input:
                return standard.capitalize()
    return None


# =====================================================
# VALIDATORS
# =====================================================
def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(pattern, email))


def is_valid_name(name):
    name = name.strip()

    # Reject long phrases
    if len(name.split()) > 2:
        return False

    # Reject non-name words
    invalid_words = [
        "plan", "details", "youtube", "creator",
        "video", "content", "channel", "explain"
    ]

    for word in invalid_words:
        if word in name.lower():
            return False

    return bool(re.match(r"^[A-Za-z ]+$", name))


# =====================================================
# MAIN AGENT NODE
# =====================================================
def agent_node(state):
    user_input = state["messages"][-1]
    user_lower = user_input.lower()

    # =====================================================
    # 1. FSM — HANDLE LEAD FLOW FIRST (NO LLM)
    # =====================================================
    if state.get("lead_stage"):

        # -------- NAME --------
        if state["lead_stage"] == "name":

            if not state.get("name") and is_valid_name(user_input):
                state["name"] = user_input

            # Smart transition
            if not state.get("email"):
                state["lead_stage"] = "email"
                state["response"] = "Please share your email."
                return state

            elif not state.get("platform"):
                state["lead_stage"] = "platform"
                state["response"] = "Which platform do you create content on?"
                return state

            else:
                # All info present
                state["lead_stage"] = ""
                mock_lead_capture(state["name"], state["email"], state["platform"])
                state["response"] = f"You're all set for {state['platform']}! We'll reach out soon."
                return state

        # -------- EMAIL --------
        elif state["lead_stage"] == "email":

            if not is_valid_email(user_input):
                state["response"] = "Please enter a valid email (example: name@gmail.com)."
                return state

            state["email"] = user_input.lower()

            # Smart skip
            if state.get("platform"):
                state["lead_stage"] = ""
                mock_lead_capture(state["name"], state["email"], state["platform"])
                state["response"] = f"You're all set for {state['platform']}! We'll reach out soon."
                return state

            else:
                state["lead_stage"] = "platform"
                state["response"] = "Which platform do you create content on?"
                return state

        # -------- PLATFORM --------
        elif state["lead_stage"] == "platform":

            platform = normalize_platform(user_input)

            if not platform:
                state["response"] = "Please enter a valid platform (YouTube, Instagram, etc.)"
                return state

            state["platform"] = platform
            state["lead_stage"] = ""

            mock_lead_capture(state["name"], state["email"], state["platform"])
            state["response"] = f"You're all set for {platform}! We'll reach out soon."
            return state

        # =====================================================
        # 3. SINGLE LLM CALL
        # =====================================================
    result = process_user_input(user_input, state["messages"])
    intent = result.get("intent", "").strip().lower()

        
    if any(word in user_lower for word in ["explain", "details", "tell me", "what is"]):
        intent = "inquiry"

    elif any(word in user_lower for word in ["buy", "subscribe", "sign up", "purchase"]):
        intent = "high_intent"

        # ✅ ALWAYS set response
    state["response"] = result.get("response", "How can I help you?")
        
        
        
    
        
        # -------- SAFE STATE UPDATE --------
    if not state.get("name") and result.get("name") and is_valid_name(result["name"]):
        state["name"] = result["name"]

    if not state.get("email") and result.get("email") and is_valid_email(result["email"]):
        state["email"] = result["email"]

    if not state.get("platform") and result.get("platform"):
        platform = normalize_platform(result["platform"])
        if platform:
            state["platform"] = platform

    state["response"] = result.get("response", "How can I help you?")

    state["intent"] = intent

    # =====================================================
    # 4. FLOW CONTROL
    # =====================================================
    if intent in ["greeting", "inquiry"]:
        return state

    elif intent == "high_intent":

        if not state.get("name"):
            state["lead_stage"] = "name"
            state["response"] = "Great! What's your name?"
            return state

        elif not state.get("email"):
            state["lead_stage"] = "email"
            state["response"] = "Please share your email."
            return state

        elif not state.get("platform"):
            state["lead_stage"] = "platform"
            state["response"] = "Which platform do you create content on?"
            return state

        else:
            mock_lead_capture(state["name"], state["email"], state["platform"])
            state["response"] = "You're all set! We'll reach out soon."
            return state

    # fallback
    state["response"] = "Sorry, I didn't understand that. Can you rephrase?"
    return state