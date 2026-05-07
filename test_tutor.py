import asyncio
import json
import sys
from app.tutor_chat.tutor_workflow import run_tutor_generation_stream

async def main():
    q = {
        'query': 'What is Newton?', 
        'topic': 'Newton', 
        'subject': 'physics', 
        'language': 'en',
        'user_preferences': {}
    }
    
    print("Testing 'What is Newton?'", file=sys.stderr)
    async for chunk in run_tutor_generation_stream(q):
        print(chunk)

if __name__ == "__main__":
    asyncio.run(main())
