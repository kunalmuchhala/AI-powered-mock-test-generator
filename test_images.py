import requests
import json
import sseclient

def test_query(query):
    print(f"\n--- Testing Query: '{query}' ---")
    url = "http://localhost:8001/tutor_chat"
    payload = {
        "query": query,
        "subject": "none",
        "language": "en"
    }
    
    response = requests.post(url, json=payload, stream=True)
    if response.status_code != 200:
        print(f"Failed: {response.status_code}")
        return
        
    client = sseclient.SSEClient(response)
    for event in client.events():
        if event.data == "[DONE]":
            break
        try:
            data = json.loads(event.data)
            if "requires_images" in data:
                print(f"Requires Images output by LLM: {data['requires_images']}")
            if "sections" in data:
                for idx, sec in enumerate(data["sections"]):
                    imgs = sec.get("images", [])
                    print(f"Section {idx+1} '{sec.get('heading', '')}' Images count: {len(imgs)}")
            if "images" in data:
                print(f"Topic Images count: {len(data['images'])}")
        except Exception as e:
            pass

if __name__ == "__main__":
    print("Starting tests...")
    test_query("hi, how are you?")
    test_query("explain string variables in python")
    test_query("show me a diagram of the human heart")
    test_query("what is the capital of France?")
