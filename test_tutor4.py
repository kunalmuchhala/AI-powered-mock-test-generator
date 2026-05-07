import asyncio
import sys
from app.tutor_chat.tutor_workflow import run_tutor_generation_stream

async def main():
    queries = [
        "Explain human physiology for NEET",
        "What is a for loop in Python?"
    ]
    for user_q in queries:
        q = {
            'query': user_q, 
            'language': 'en',
            'user_preferences': {
                'exam_type': 'NEET'
            }
        }
        
        print(f"\n--- Testing '{user_q}' ---", file=sys.stderr)
        async for chunk in run_tutor_generation_stream(q):
            print(f"[{user_q}] RESULT:", chunk[:150] + "...")

if __name__ == "__main__":
    asyncio.run(main())
