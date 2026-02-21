from twilio.rest import Client
import os

def send_sms(message: str) -> bool:
    """
    Send SMS via Twilio
    
    Args:
        message: Text message to send
    
    Returns:
        True if successful, False otherwise
    """
    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")
    from_number = os.getenv("TWILIO_FROM_NUMBER")
    to_number = os.getenv("TWILIO_TO_NUMBER")
    
    required_vars = {
        "TWILIO_ACCOUNT_SID": account_sid,
        "TWILIO_AUTH_TOKEN": auth_token,
        "TWILIO_FROM_NUMBER": from_number,
        "TWILIO_TO_NUMBER": to_number
    }
    
    for var_name, value in required_vars.items():
        if not value:
            raise ValueError(f"{var_name} not set in environment")
    
    client = Client(account_sid, auth_token)
    
    try:
        sms = client.messages.create(
            body=message,
            from_=from_number,
            to=to_number
        )
        print(f"SMS sent successfully. SID: {sms.sid}")
        return True
    except Exception as e:
        print(f"Error sending SMS: {e}")
        return False
