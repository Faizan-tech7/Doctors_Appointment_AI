import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    
)

model = genai.GenerativeModel(
    "models/gemini-3.8-flash"
)

def ask_gemini(prompt):
    response = model.generate_content(
        prompt
    )

    return response.text