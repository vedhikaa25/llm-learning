import os
from dotenv import load_dotenv
import requests
import time


user_question = input("Ask someThing? ")
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print(api_key is not None)

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

headers = {
    "x-goog-api-key" : api_key,
    "Content-Type" : "application/json"

} 

def ask_question(question):
    body = {
    "contents" : history
    }
    for attempt in range(3):
        response = requests.post(url, headers=headers ,json=body ,timeout=30)
        if response.status_code == 200:
            print(response.status_code)
            print(response.json())
        
            data = response.json()
            print(data["usageMetadata"]["totalTokenCount"])
            return data["candidates"][0]["content"]["parts"][0]["text"]

        elif response.status_code == 503:
            print(f"The server is busy.{attempt +1} of 3 completed.Waiting for 5 seconds....")
            time.sleep(5)


    else:
        return None

    return None
history =[]

while True:
        user_question = input("ASk something? ")
        if user_question == "quit":
            break

        history.append({"role" : "user","parts" : [{"text" : user_question}]})
        answer = ask_question(history)

        if answer is None:
             print("Something went Wrong")
             history.pop()
             continue

        history.append({"role" : "model","parts" : [{"text" : answer}]})
        print("Gemini:", answer)

        








    
  





