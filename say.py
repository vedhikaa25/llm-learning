import requests

response = requests.post(
   "https://httpbin.org/anything",
   params={"topic" : "recursion"},
   headers={"x-my-header": "hello", "Authorization": "Bearer test123"},
   json={"name": "priya", "age": 21, "active": True},
   timeout=30
)

import json
print(json.dumps(response.json(), indent=2))

