from anthropic import Anthropic
import os

def summarize_weather(weather_data: str) -> str:
    """
    Use Claude to summarize weather in 3 sentences
    
    Args:
        weather_data: Formatted weather information
    
    Returns:
        3-sentence weather summary
    """
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not set in environment")
    
    client = Anthropic()
    
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": f"{weather_data}\n\nPlease summarize this weather for my morning in exactly 3 sentences. Be concise and practical."
            }
        ]
    )
    
    return message.content[0].text
