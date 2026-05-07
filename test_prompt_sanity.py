import sys
import os

# Add the current directory to sys.path to allow imports from 'app'
sys.path.append(os.getcwd())

from app.tutor_chat.tutor_prompts import get_tutor_prompt

def check_prompt(query, topic="none", is_off_topic=True):
    print(f"\n--- Testing Query: '{query}' ---")
    prompt = get_tutor_prompt(
        subject="none",
        topic=topic,
        context="",
        query=query,
        language="en",
        user_preferences={"exam_type": "ssc"},
        is_off_topic=is_off_topic,
        exam_type="ssc"
    )
    
    if "CRITICAL INSTRUCTIONS FOR GREETINGS" in prompt:
        print("Mode: GREETING (Card UI expected)")
    elif "CRITICAL INSTRUCTIONS FOR TIME/DATE QUERIES" in prompt:
        print("Mode: UTILITY (Simple Text expected)")
    elif "CRITICAL INSTRUCTIONS:" in prompt:
        print("Mode: ACADEMIC (Structured sections expected)")
    else:
        print("Mode: UNKNOWN")

check_prompt("Hi, how are you?")
check_prompt("What is today's date?")
check_prompt("What is gravity?", topic="Gravity", is_off_topic=False)
