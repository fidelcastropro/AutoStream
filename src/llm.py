# from google import genai
# import os
# from dotenv import load_dotenv
# import time

# load_dotenv()

# client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# def generate(prompt: str) -> str:
#     for i in range(5):  # retry up to 5 times
#         try:
#             response = client.models.generate_content(
#                 model="gemini-2.5-flash",
#                 contents=prompt,
#             )
#             return response.text.strip()

#         except Exception as e:
#             print(f"Retry {i+1}: {e}")
#             time.sleep(3)

#     return '{"intent": "inquiry", "name": "", "email": "", "platform": "", "response": "System is busy. Please try again."}'





from groq import Groq
import os
from dotenv import load_dotenv
import time

load_dotenv()

# client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate(prompt: str) -> str:
    for i in range(5):  # retry up to 5 times
        try:
            response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # ✅ correct Groq model name
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
            )
            return response.choices[0].message.content.strip()

        except Exception as e:
            print(f"Retry {i+1}: {e}")
            time.sleep(3)

    return '{"intent": "inquiry", "name": "", "email": "", "platform": "", "response": "System is busy. Please try again."}'