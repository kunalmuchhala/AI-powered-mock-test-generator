try:
    print("Importing app.workflow...")
    from app import workflow
    print("Success.")

    print("Importing app.tutor_chat.tutor_workflow...")
    from app.tutor_chat import tutor_workflow
    print("Success.")

    print("Importing app.main...")
    from app import main
    print("Success.")

except ImportError as e:
    print(f"ImportError: {e}")
    exit(1)
except Exception as e:
    print(f"Error: {e}")
    exit(1)
