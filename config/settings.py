# config/settings.py

INDUSTRIES = {
    "tpe": {
        "name": "TPE Polymers",
        "topics": [
            "TPE material innovations",
            "sustainable polymers",
            "TPE applications in automotive",
            "polymer industry trends",
            "TPE vs rubber comparison"
        ],
        "tone": "professional and technical"
    },
    "hotel": {
        "name": "Hotel & Hospitality",
        "topics": [
            "hotel guest experience",
            "hospitality industry trends",
            "hotel technology innovations",
            "sustainable hospitality",
            "luxury hotel services"
        ],
        "tone": "warm and engaging"
    }
}

POST_SCHEDULE = {
    "frequency": "daily",
    "time": "09:00"
}

MODEL = "llama-3.3-70b-versatile"  # Free Groq model
MAX_TOKENS = 300