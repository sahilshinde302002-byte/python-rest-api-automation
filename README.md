# Python REST API Automation

## Project Overview
This project demonstrates Python-based REST API automation using the Requests library and JSON. It retrieves data from APIs, sends POST requests, handles API errors, and processes JSON data.

## Technologies Used
- Python
- Requests Library
- REST APIs
- JSON
- Git
- GitHub
- VS Code

## Project Features

### 1. GET API Automation
- Retrieves user information from a REST API.
- Processes API responses using Python.
- Saves user data into a JSON file.

### 2. POST API Automation
- Sends data to a REST API using HTTP POST.
- Handles server responses.
- Displays the response in JSON format.

### 3. API Error Handling
- Handles connection errors.
- Handles timeout errors.
- Handles HTTP errors.
- Uses try-except for exception handling.

### 4. JSON Automation
- Reads JSON data.
- Writes data into JSON files.
- Filters users based on city.
- Saves filtered information into a separate JSON file.

## Installation and Setup

### Step 1: Install Python
Install Python on your computer.

### Step 2: Install Requests
Open the VS Code terminal and run:

```bash
python -m pip install requests
```

### Step 3: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 4: Open the Project Folder

```bash
cd python-rest-api-automation
```

## How to Run the Project

Run each Python program separately:

```bash
python main.py
```

```bash
python post_api.py
```

```bash
python error_handling.py
```

```bash
python json_automation.py
```

If you have created the optional JSON reader:

```bash
python read_json.py
```

## Project Structure

```text
Python-REST-API-Automation/
│
├── main.py
├── post_api.py
├── error_handling.py
├── json_automation.py
├── read_json.py
├── users.json
├── all_users.json
├── filtered_users.json
└── README.md
```

## API Used

JSONPlaceholder: https://jsonplaceholder.typicode.com/

This is a free testing API used for practicing GET and POST requests.

Note: POST requests on JSONPlaceholder return simulated responses and do not permanently save data.

## Learning Outcomes

- Understanding REST API concepts.
- Working with GET and POST methods.
- Handling API errors using Python.
- Reading and writing JSON files.
- Filtering API data.
- Managing source code using Git and GitHub.

## Author

Sahil Shinde

GitHub: https://github.com/sahilshinde302002-byte

LinkedIn: https://linkedin.com/in/sahil-shinde-7322b3235