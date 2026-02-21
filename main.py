import os
from datetime import time
from dotenv import load_dotenv
from apscheduler.schedulers.background import BackgroundScheduler
from weather import fetch_weather, format_weather_data
from ai_service import summarize_weather
from sms_service import send_sms

# Load environment variables from .env file
load_dotenv()


def morning_weather_job():
    """
    Main job that runs at 7am:
    1. Fetch weather data
    2. Summarize with Claude
    3. Send via SMS
    """
    try:
        print("🌤️  Starting morning weather notification job...")
        
        # Step 1: Fetch weather
        location = os.getenv("WEATHER_LOCATION", "San Francisco")
        print(f"📍 Fetching weather for {location}...")
        weather = fetch_weather(location)
        formatted_weather = format_weather_data(weather)
        print(f"✅ Weather data fetched successfully")
        
        # Step 2: Summarize with Claude
        print("🤖 Sending to Claude for summarization...")
        summary = summarize_weather(formatted_weather)
        print(f"✅ Summary generated:\n{summary}")
        
        # Step 3: Send SMS
        sms_message = f"☀️ Morning Weather Summary:\n\n{summary}"
        print("📱 Sending SMS...")
        send_sms(sms_message)
        print("✅ SMS sent successfully!\n")
        
    except Exception as e:
        print(f"❌ Error in morning_weather_job: {e}")
        # Optionally send error notification
        error_message = f"❌ Weather notification failed: {str(e)}"
        try:
            send_sms(error_message)
        except:
            print("Could not send error notification via SMS")


def start_scheduler():
    """Start the background scheduler"""
    scheduler = BackgroundScheduler()
    
    # Schedule job for 7:00 AM every day
    scheduler.add_job(
        morning_weather_job,
        'cron',
        hour=7,
        minute=0,
        id='morning_weather_job'
    )
    
    scheduler.start()
    print("✅ Scheduler started! Job scheduled for 7:00 AM daily")
    
    try:
        # Keep the scheduler running
        while True:
            input("")
    except (KeyboardInterrupt, SystemExit):
        print("\n⛔ Shutting down scheduler...")
        scheduler.shutdown()


if __name__ == "__main__":
    start_scheduler()
