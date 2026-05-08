# linkedin/linkedin_poster.py

import os
import json
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

class LinkedInPoster:
    def __init__(self):
        self.token = os.getenv("LINKEDIN_ACCESS_TOKEN")
        self.log_path = "output/posts_log.json"
        self.person_urn = self._get_person_urn()

    def _get_person_urn(self):
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        }
        response = requests.get(
            "https://api.linkedin.com/v2/userinfo",
            headers=headers
        )
        data = response.json()
        return data.get("sub")

    def save_to_log(self, post, topic, industry):
        with open(self.log_path, "r") as f:
            logs = json.load(f)

        logs.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "industry": industry,
            "topic": topic,
            "post": post
        })

        with open(self.log_path, "w") as f:
            json.dump(logs, f, indent=4)

        print(f"✅ Post saved to log.")

    def post(self, post, topic, industry):
        headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0"
        }

        payload = {
            "author": f"urn:li:person:{self.person_urn}",
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {
                        "text": post
                    },
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }

        response = requests.post(
            "https://api.linkedin.com/v2/ugcPosts",
            headers=headers,
            json=payload
        )

        if response.status_code == 201:
            print("✅ Posted to LinkedIn successfully!")
        else:
            print(f"❌ LinkedIn Error: {response.status_code} - {response.text}")

        self.save_to_log(post, topic, industry)