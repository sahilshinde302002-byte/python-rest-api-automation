
import requests
import json

# API URL
url = "https://jsonplaceholder.typicode.com/posts"

# Data to send
data = {
    "title": " Sahil's Python Project",
    "body": "Learning Python REST API Automation",
    "userId": 1
}

try:
    # Send POST request
    response = requests.post(
        url,
        json=data,
        timeout=10
    )

    # Check response
    response.raise_for_status()

    # Convert response into JSON
    result = response.json()

    print("POST Request Successful!")
    print("Status Code:", response.status_code)

    print("\nServer Response:")
    print(json.dumps(result, indent=4))

except requests.exceptions.RequestException as error:
    print("API Error:", error)
