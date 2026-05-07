import sys
import os
import re

# Add the current directory to sys.path to allow imports from 'app'
sys.path.append(os.getcwd())

def normalize_query(q: str) -> str:
    # Strip punctuation and normalize whitespace
    return re.sub(r'[^\w\s]', '', q.lower().strip())

def test_is_trivial(query):
    q_clean = normalize_query(query)
    
    trivial_keywords = [
        "hi", "hello", "hey", "hola", "namaste", "how are you", 
        "whats up", "who are you", "good morning", "good evening", 
        "good afternoon", "thanks", "thank you", "bye", "goodbye",
        "date", "time", "today", "today date"
    ]
    
    # Check if normalized query matches keywords or starts with them followed by space
    is_trivial = any(q_clean == kw or q_clean.startswith(kw + " ") for kw in trivial_keywords)
    
    # Additional check for colloquial ways of asking for date/time/help
    if not is_trivial:
        # Catch "what is/whats/tell me" + "date/time/today"
        patterns = [
            r'^(what|whats|tell me|show me).*(date|time|today)',
            r'^(how are you|how r u|how are u)',
            r'^(who are you|who r u|who are u)',
            r'^(hi|hello|hey|hola|namaste)$'
        ]
        is_trivial = any(re.search(p, q_clean) for p in patterns)
    
    # Final check for very short queries
    if not is_trivial and len(q_clean.split()) <= 3:
        is_trivial = any(kw in q_clean for kw in ["date", "time", "today", "hi", "hello", "help"])
        
    print(f"Query: '{query}' -> is_trivial: {is_trivial}")

queries = [
    "Hi",
    "Hello",
    "hi, how are you ?",
    "What is today's date?",
    "Tell me the time",
    "Today's date",
    "how are you?",
    "What is photosynthesis?",
    "Show me a map of India",
    "What's up?",
    "Today"
]

print("--- Testing improved is_trivial logic ---")
for q in queries:
    test_is_trivial(q)
