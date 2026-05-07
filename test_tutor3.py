import asyncio
import sys
from app.tutor_chat.tutor_workflow import run_tutor_generation_stream

async def main():
    queries = [
        "What is Newton?",
        "What is the Solar System?",
        "Structure of an atom",
        "What is a volcano?",
        "Explain the human heart",
        "What is a black hole?"
    ]
    for user_q in queries:
        q = {
            'query': user_q + '\n\n[User Profile Context: Exam: NEET]', 
            'language': 'en',
        }
        
        print(f"\n--- Testing '{user_q}' ---", file=sys.stderr)
        async for chunk in run_tutor_generation_stream(q):
            print(f"[{user_q}] RESULT:", chunk[:150] + "...")

if __name__ == "__main__":
    asyncio.run(main())
