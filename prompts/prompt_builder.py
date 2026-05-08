# prompts/prompt_builder.py

import random
from config.settings import INDUSTRIES

class PromptBuilder:
    def __init__(self, industry_key):
        self.industry = INDUSTRIES[industry_key]

    def build(self):
        topic = random.choice(self.industry["topics"])
        tone = self.industry["tone"]
        name = self.industry["name"]

        prompt = f"""
You are a LinkedIn content expert for the {name} industry.
Write a LinkedIn post about: {topic}
Tone: {tone}
Requirements:
- Maximum 150 words
- Include 3 relevant hashtags at the end
- Make it engaging and professional
- No emojis overload, max 1-2
- End with a question to drive engagement
Only return the post text, nothing else.
"""
        return prompt, topic