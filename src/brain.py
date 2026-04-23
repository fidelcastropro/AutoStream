from src.llm import generate
from src.rag_pipeline import load_knowledge
import json
import re

def clean_json(text):
    text = re.sub(r"```json|```", "", text)
    return text.strip()

def process_user_input(user_input: str, history: list):
    knowledge = load_knowledge()
    conversation = "\n".join(history[-5:])  # last 5 messages


    prompt = f"""
    You are an intent classifier.You are implemented to talk with real time customers who are visiting our product portal for enquiry and buying. You want to clearly classify whether the customer is just talking with you(greeting intent) or the customer is just wanted to know the pricing plans of our product(inquiry intent) or The customer is really interested to buy our plans(high intent). Finally based on the intend respond.

    Conversation History:
    {conversation}

    Current User Input:
    {user_input}

    Your job is to:
    1.Classify the user input into EXACTLY one of these:
    - greeting → casual messages like hi, hello
    - inquiry → asking about product, pricing, features, plans
    - high_intent → user clearly wants to sign up, try, or purchase
    2. Extract:
    - name (if present) - Only extract name if it is clearly a person's name (e.g., "My name is John").
    Do NOT extract role descriptions like as name.
    - email (if present)
    - platform (YouTube, Instagram, etc.)
    3. If intent is inquiry → answer using knowledge
    4. If greeting → respond naturally
    5. If high_intent → DO NOT collect details yet, just acknowledge
    
    IMPORTANT RULES:
    - Asking about pricing = inquiry
    - Saying "I want to subscribe / buy / try" = high_intent
    - Use ONLY the knowledge below for answers
    - If user already showed high intent earlier → continue lead collection
    - Do NOT restart conversation
    - Be consistent with previous context

    Return STRICT JSON ONLY:
    {{
    "intent": "",
    "name": "",
    "email": "",
    "platform": "",
    "response": ""
    }}

    Knowledge:
    {knowledge}

"""

    raw_output = generate(prompt)
    cleaned = clean_json(raw_output)

    # 🔥 Parse JSON safely
    try:
        return json.loads(cleaned)
    except:
        return {
            "intent": "inquiry",
            "name": "",
            "email": "",
            "platform": "",
            "response": "Sorry, I couldn't understand properly."
        }