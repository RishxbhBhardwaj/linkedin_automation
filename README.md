# LinkedIn Post Automation System
### AI Automation Internship Assignment — USP Polymers LLP

## Overview
An automated LinkedIn post generation and publishing system built for two industries:
- **TPE (Thermoplastic Elastomers) / Polymers**
- **Hotel & Hospitality**

## Tech Stack
| Tool | Purpose | Cost |
|------|---------|------|
| Groq API (Llama 3.3 70B) | AI post generation | Free |
| LinkedIn API (UGC Posts) | Live posting | Free |
| Python `schedule` library | Daily scheduling | Free |
| `python-dotenv` | Secure API key management | Free |

**Total Cost: $0**

## Project Structure

linkedin_automation/
├── .env                        # API keys
├── main.py                     # Entry point
├── requirements.txt            # Dependencies
├── config/
│   └── settings.py             # Industry configs
├── prompts/
│   └── prompt_builder.py       # Prompt generation
├── generator/
│   └── post_generator.py       # Groq API integration
├── scheduler/
│   └── scheduler.py            # Post scheduling
├── linkedin/
│   └── linkedin_poster.py      # LinkedIn API integration
└── output/
└── posts_log.json          # Post logs

## Automation Flow
main.py → settings.py → prompt_builder.py → post_generator.py → linkedin_poster.py → posts_log.json

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/linkedin_automation.git
cd linkedin_automation
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file:
GROQ_API_KEY=your_groq_api_key
LINKEDIN_ACCESS_TOKEN=your_linkedin_token

### 5. Run the system
```bash
python main.py
```

## Features
- ✅ AI-generated posts using free Groq LLM
- ✅ Two industry support (TPE & Hotel)
- ✅ Live posting to LinkedIn profile
- ✅ Daily scheduling
- ✅ Post logging with timestamps
- ✅ OOP architecture
- ✅ Zero cost implementation

## Sample Generated Posts

### TPE Polymers
> As the TPE polymers industry continues to evolve, there is a growing focus on sustainable polymers...
> #SustainablePolymers #TPEindustry #EcoFriendlyMaterials

### Hotel & Hospitality
> As we navigate the evolving landscape of the hospitality industry...
> #HospitalityTrends #HotelIndustry #SustainableTourism