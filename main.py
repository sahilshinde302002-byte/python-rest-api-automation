
import requests
import json

# API URL
url = "https://jsonplaceholder.typicode.com/users"

try:
    # Send GET request
    response = requests.get(url, timeout=10)

    # Check API response
    response.raise_for_status()

    # Convert response into JSON
    users = response.json()

    print("API Connected Successfully!")
    print("Total Users:", len(users))

    # Display user details
    for user in users:
        print("Name:", user["name"])
        print("Email:", user["email"])
        print("--------------------")

    # Save data into JSON file
    with open("users.json", "w") as file:
        json.dump(users, file, indent=4)

    print("Data saved successfully!")

except requests.exceptions.RequestException as error:
    print("API Error:", error)
