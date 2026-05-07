import urllib.request
import json

url = "http://localhost:8000/tutor_chat"
payload = {
    "query": "Hi",
    "language": "en",
    "user_preferences": {
        "exam_type": "ssc",
        "exam_category": "SSC",
        "exam_stage": "Pre",
        "target_year": "2026",
        "daily_study_hours": "2 hours",
        "level": "Beginner",
        "language": "en"
    }
}

data = json.dumps(payload).encode('utf-8')
req = urllib.request.Request(url, data=data, method='POST')
req.add_header('Content-Type', 'application/json')

print(f"Sending request to {url}...")
try:
    with urllib.request.urlopen(req, timeout=30) as response:
        print(f"Status Code: {response.getcode()}")
        print(f"Response Body: {response.read().decode('utf-8')}")
except urllib.error.HTTPError as e:
    print(f"HTTP Error: {e.code}")
    print(f"Error Body: {e.read().decode('utf-8')}")
except Exception as e:
    print(f"Error: {e}")
