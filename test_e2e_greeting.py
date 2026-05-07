import sys
import os
import asyncio
import json

# Add the current directory to sys.path to allow imports from 'app'
sys.path.append(os.getcwd())

from app.tutor_chat.tutor_workflow import run_tutor_generation_stream

async def test_endpoint():
    print("Testing tutor_chat streaming endpoint with 'Hello'...")
    
    parsed_query = {
        "query": "Hello",
        "original_query": "Hello",
        "subject": "none",
        "topic": "none",
        "language": "en",
        "user_preferences": None
    }
    
    stream = run_tutor_generation_stream(parsed_query)
    
    final_json = ""
    async for chunk in stream:
        final_json += chunk
        
    print("\n--- Final Streamed Response ---")
    try:
        data = json.loads(final_json)
        print(json.dumps(data, indent=2))
        
        if not data.get("is_simple_text") and len(data.get("sections", [])) > 0:
            print("\nSUCCESS: The response is structured and not is_simple_text.")
        else:
            print("\nFAIL: The response is still is_simple_text or has no sections.")
    except Exception as e:
        print(f"Error parsing JSON: {e}")
        print("Raw output:", final_json)

if __name__ == "__main__":
    asyncio.run(test_endpoint())
