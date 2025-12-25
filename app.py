"""
Gemini API Chatbot

A command-line interface for interacting with Google's Gemini 2.5 Flash API.
Maintains conversation history for context-aware responses.
"""

import os
import sys
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Configuration
API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
API_KEY = os.getenv("GEMINI_API_KEY")

# Validate API key
if not API_KEY:
    print("Error: GEMINI_API_KEY not found in environment variables.")
    print("Please create a .env file with your API key.")
    sys.exit(1)

# HTTP headers for API requests
HEADERS = {
    "Content-Type": "application/json",
    "x-goog-api-key": API_KEY,
}

# System instruction for the AI
SYSTEM_INSTRUCTION = {
    "parts": [
        {"text": "You are a helpful assistant that helps people find information."}
    ]
}

# Conversation history
history = []


def get_user_input():
    """Get input from the user with error handling."""
    try:
        return input("Your prompt: ")
    except (EOFError, KeyboardInterrupt):
        print("\n\nGoodbye!")
        sys.exit(0)


def send_message(user_message):
    """
    Send a message to the Gemini API and return the response.
    
    Args:
        user_message (str): The user's message
        
    Returns:
        str: The AI's response, or None if there was an error
    """
    # Add user message to history
    history.append({
        "role": "user",
        "parts": [{"text": user_message}]
    })

    # Prepare request body
    body = {
        "system_instruction": SYSTEM_INSTRUCTION,
        "contents": history
    }

    try:
        # Send request to API
        response = requests.post(API_URL, headers=HEADERS, json=body, timeout=30)
        
        # Check for HTTP errors
        if not response.ok:
            print(f"\nError: API request failed with status {response.status_code}")
            print(f"Details: {response.text}\n")
            # Remove the failed user message from history
            history.pop()
            return None

        # Parse response
        data = response.json()
        
        # Extract AI response text
        ai_response = data["candidates"][0]["content"]["parts"][0]["text"]
        
        # Add AI response to history
        history.append({
            "role": "model",
            "parts": [{"text": ai_response}]
        })
        
        return ai_response
        
    except requests.exceptions.Timeout:
        print("\nError: Request timed out. Please try again.\n")
        history.pop()
        return None
    except requests.exceptions.RequestException as e:
        print(f"\nError: Network error occurred: {e}\n")
        history.pop()
        return None
    except (KeyError, IndexError) as e:
        print(f"\nError: Unexpected response format: {e}\n")
        history.pop()
        return None


def main():
    """Main application loop."""
    print("Gemini Chatbot - Type 'exit' or 'quit' to end the conversation\n")
    
    while True:
        # Get user input
        user_input = get_user_input()
        
        # Check for exit commands
        if user_input.lower().strip() in ["exit", "quit"]:
            print("\nGoodbye!")
            break
        
        # Skip empty input
        if not user_input.strip():
            continue
        
        # Send message and get response
        response = send_message(user_input)
        
        # Display response
        if response:
            print(f"\nGemini: {response}\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
        sys.exit(0)

