import google.generativeai as genai
import os
from typing import List, Dict
from dotenv import load_dotenv

# Ensure environment variables are loaded
load_dotenv()

# Get the API key from environment variables
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in environment variables. Please check your .env file.")

# Initialize Gemini client explicitly with the key
genai.configure(api_key=api_key)

# Use gemini-flash-lite-latest for efficient responses
# We initialize the model with a system instruction for better formatting.
model = genai.GenerativeModel(
    'gemini-flash-lite-latest',
    system_instruction=(
        "You are the CVA Technical Assistant, a professional and helpful AI. "
        "Your responses must be clean, well-structured, and easy to read. "
        "Use Markdown for formatting: "
        "- Use headings (###) for sections. "
        "- Use bullet points for lists. "
        "- Use bold text for key terms. "
        "- Use code blocks (```language) for any technical snippets or commands. "
        "Keep your tone professional yet accessible."
    )
)

def generate_response(intent: str, message: str, history: List[Dict[str, str]] = None):
    """
    Generates a response using Google's Gemini 1.5 Flash model.
    Includes context from conversation history if provided.
    """

    # Format history for Gemini's native format
    gemini_history = []
    if history:
        for entry in history:
            gemini_history.append({"role": "user", "parts": [entry["user"]]})
            gemini_history.append({"role": "model", "parts": [entry["bot"]]})

    # Construct the chat session with history
    chat = model.start_chat(history=gemini_history)

    # Prepend intent to the message for better guidance
    prompt = f"[Intent: {intent}] {message}"

    response = chat.send_message(prompt)

    return response.text

def generate_streaming_response(intent: str, message: str, history: List[Dict[str, str]] = None):
    """
    Generates a streaming response using Google's Gemini 1.5 Flash model.
    Yields each chunk of the response as it arrives.
    """
    gemini_history = []
    if history:
        for entry in history:
            gemini_history.append({"role": "user", "parts": [entry["user"]]})
            gemini_history.append({"role": "model", "parts": [entry["bot"]]})

    chat = model.start_chat(history=gemini_history)
    prompt = f"[Intent: {intent}] {message}"

    response = chat.send_message(prompt, stream=True)

    for chunk in response:
        if chunk.text:
            yield chunk.text