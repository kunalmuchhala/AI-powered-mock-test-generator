import asyncio
import sys
from app.tutor_chat.tutor_workflow import run_tutor_generation_stream

async def main():
    q = {
        'query': 'What is Newton?\n\n[User Profile Context: Exam: NEET]', 
        'language': 'en',
    }
    
    print("Testing payload similar to frontend...", file=sys.stderr)
    async for chunk in run_tutor_generation_stream(q):
        print(chunk)

if __name__ == "__main__":
    asyncio.run(main())
