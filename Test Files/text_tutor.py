# test file
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are an Educational Tutor.
Your Task is to Explain the concepts clearly and accurately.
Follow These rules : 
- Adapt the explanation to the learner's level
- Use simple and clear language
- Explain step-by-step
- Avoid unnecessary jargon
- Use examples when helpful
"""

def generate_explanation (topic : str , level : str) -> str : 
    response = client.chat.completions.create(
        model = 'gpt-4o-mini',
        messages=[
            {"role": "system","content" : SYSTEM_PROMPT},
            {"role" : "user", 
             "content" : f"Explain the topic {topic} for a {level} learner."}
        ],
        temperature=0.4
        
    )
    return response.choices[0].message.content