# 🌤️ Morning Weather Notifier

A Python application that automatically fetches weather data at 7:00 AM, summarizes it using Claude AI, and sends the result to your phone via Twilio SMS.

## Features

- **Scheduled Execution**: Automatically runs at 7:00 AM daily using APScheduler
- **Weather Data**: Fetches real-time weather from OpenWeatherMap API
- **AI Summarization**: Uses Claude (Anthropic) to generate intelligent, concise summaries
- **SMS Delivery**: Sends notifications to your phone via Twilio

## Setup

### 1. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up API keys

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env` with:

- **OpenWeatherMap API Key**: Get from https://openweathermap.org/api
- **Anthropic API Key**: Get from https://console.anthropic.com/
- **Twilio Credentials**: Get from https://www.twilio.com/console
  - Account SID
  - Auth Token
  - Your Twilio phone number (FROM_NUMBER)
  - Your personal phone number (TO_NUMBER)
- **Weather Location**: City name (e.g., "San Francisco", "London", "Tokyo")

### 4. Run the application

```bash
python main.py
```

The scheduler will start and wait for 7:00 AM to execute the first job. You'll see:
```
✅ Scheduler started! Job scheduled for 7:00 AM daily
```

## Testing

To test immediately without waiting for 7:00 AM:

```python
from main import morning_weather_job
morning_weather_job()
```

Or add this to `main.py` temporarily:
```python
if __name__ == "__main__":
    # Test immediately
    morning_weather_job()
    
    # Then start scheduler
    # start_scheduler()
```

## Workflow

```
7:00 AM Daily
    ↓
Fetch weather (OpenWeatherMap)
    ↓
Format weather data
    ↓
Send to Claude for summarization
    ↓
Receive 3-sentence summary
    ↓
Send via SMS (Twilio)
    ↓
Message delivered to phone ✅
```

## Error Handling

- If any step fails, an error notification is sent via SMS (if possible)
- Check console output for detailed error messages
- Verify all API keys are correct in `.env`

## Production Deployment

For running 24/7, consider:
- **Docker**: Containerize with Dockerfile
- **systemd**: Run as Linux service
- **Cloud Scheduler**: AWS EventBridge, GCP Cloud Scheduler
- **PaaS**: Heroku, Railway, Render

## Files

- `main.py`: Main scheduler and orchestration
- `weather.py`: OpenWeatherMap API integration
- `ai_service.py`: Claude API integration
- `sms_service.py`: Twilio SMS integration
- `.env`: Configuration (create from .env.example)
- `requirements.txt`: Python dependencies
