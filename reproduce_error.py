from dotenv import load_dotenv
import os
load_dotenv()

from app.services.intent_service import detect_intent
from app.services.llm_service import generate_response
from app.services.memory_service import get_history, save_message

user_id = "test_user"
message = "hello"

try:
    history = get_history(user_id)
    print("History fetched")
    intent = detect_intent(message)
    print(f"Intent detected: {intent}")
    bot_response = generate_response(intent, message)
    print(f"Response generated: {bot_response}")
    save_message(user_id, message, bot_response)
    print("Message saved")
except Exception as e:
    print(f"Error: {e}")
