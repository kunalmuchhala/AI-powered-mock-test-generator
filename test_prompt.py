import sys
import os

# Add the current directory to sys.path to allow imports from 'app'
sys.path.append(os.getcwd())

try:
    from app.tutor_chat.tutor_prompts import get_tutor_prompt
    print("Import successful.")
    
    # Mock data
    prompt = get_tutor_prompt(
        subject="none",
        topic="NASA",
        context="",
        query="What is NASA?",
        language="en",
        user_preferences={"exam_type": "ssc"},
        is_off_topic=True,
        exam_type="ssc"
    )
    print("Prompt generated successfully!")
    print(prompt[:100] + "...")
except Exception as e:
    import traceback
    print("Error detected:")
    traceback.print_exc()
