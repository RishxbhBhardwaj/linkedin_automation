# scheduler/scheduler.py

import schedule
import time
from config.settings import POST_SCHEDULE
from prompts.prompt_builder import PromptBuilder
from generator.post_generator import PostGenerator
from linkedin.linkedin_poster import LinkedInPoster

class PostScheduler:
    def __init__(self, industry_key):
        self.industry_key = industry_key
        self.builder = PromptBuilder(industry_key)
        self.generator = PostGenerator()
        self.poster = LinkedInPoster()

    def run_once(self):
        print(f"\n🚀 Generating post for: {self.industry_key.upper()}")
        prompt, topic = self.builder.build()
        post = self.generator.generate(prompt)
        print(f"\n📝 Generated Post:\n{post}\n")
        self.poster.post(post, topic, self.industry_key)

    def start(self):
        post_time = POST_SCHEDULE["time"]
        schedule.every().day.at(post_time).do(self.run_once)
        print(f"⏰ Scheduler started — posts daily at {post_time}")
        while True:
            schedule.run_pending()
            time.sleep(60)