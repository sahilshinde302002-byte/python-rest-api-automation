
import requests
import json

# API URL
url = "https://jsonplaceholder.typicode.com/users"

try:
    # Get data from API
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    users = response.json()

    print("Total Users:", len(users))

    # Save all users into JSON file
    with open("all_users.json", "w") as file:
        json.dump(users, file, indent=4)

    print("All users saved successfully!")

    # Filter users by city
    filtered_users = []

    for user in users:
        if user["address"]["city"] == "Gwenborough":
            filtered_users.append({
                "name": user["name"],
                "email": user["email"],
                "city": user["address"]["city"]
            })

    # Save filtered data
    with open("filtered_users.json", "w") as file:
        json.dump(filtered_users, file, indent=4)

    print("Filtered users saved successfully!")

    # Read filtered JSON file
    with open("filtered_users.json", "r") as file:
        saved_data = json.load(file)

    print("\nFiltered User Details:")

    for user in saved_data:
        print("Name:", user["name"])
        print("Email:", user["email"])
        print("City:", user["city"])

except requests.exceptions.RequestException as error:
    print("API Error:", error)

except (KeyError, TypeError, ValueError) as error:
    print("Data Processing Error:", error)

except OSError as error:
    print("File Error:", error)
