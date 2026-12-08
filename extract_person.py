import json
from gemini_client import ask_question




def extract_person(text):
    prompt = f"""Extract details from this text and reply with ONLY valid JSON, no extra words.
    Use exactly these keys: name (string), age (number), skills (list of strings).
    Text: {text}"""
    history = [{"role": "user", "parts": [{"text" : prompt}]}]
    answer = ask_question(history)

    if answer is None:
        return None
    
    try:
        data = json.loads(answer)
        return data
    except json.JSONDecodeError:
        return None

    
person = input("Enter the details")

print(extract_person(person))

