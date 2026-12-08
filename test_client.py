import requests

response = requests.post(
    url="http://127.0.0.1:8000/ask",
    json={"question": "What is Recursion?"},
    timeout= 30      
)

print(response.status_code)
print(response.json())
