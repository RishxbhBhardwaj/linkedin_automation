# generator/post_generator.py

import os
from groq import Groq
from dotenv import load_dotenv
from config.settings import MODEL, MAX_TOKENS

load_dotenv()

class PostGenerator:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def generate(self, prompt):
        response = self.client.chat.completions.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content.strip()