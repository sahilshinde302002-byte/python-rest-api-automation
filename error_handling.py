
import requests

url = "https://httpbin.org/status/404"
try:
    print("Sending API Request...")

    # Send GET request with timeout
    response = requests.get(url, timeout=5)

    # Check HTTP errors
    response.raise_for_status()

    # Get JSON data
    data = response.json()

    print("API Request Successful!")
    print("Status Code:", response.status_code)
    print("Post Title:", data["title"])

except requests.exceptions.Timeout:
    print("Error: API request timed out!")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to server!")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.RequestException as error:
    print("Request Error:", error)

print("Program Finished!")
