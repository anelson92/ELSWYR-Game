# ZIP Code Lookup Microservice

## Overview

This microservice allows a Python application to retrieve location information based on a United States ZIP code. It uses Flask to create an HTTP server that communicates with the external [Zippopotam.us API](https://api.zippopotam.us/).

The microservice accepts a five-digit ZIP code and returns the corresponding ZIP code, city, and state in JSON format.

The microservice runs independently of the main application and communicates using HTTP GET requests.

## 1. How to Run the Microservice

### Requirements

- Python 3
- Flask
- Requests

Install the required dependencies:

```bash
python -m pip install flask requests
```

Start the microservice from the project root:

```bash
python microservices/zip_service.py
```

The microservice runs locally at:

```text
http://localhost:5001
```

The server must remain running while the main application sends requests.

## 2. How to REQUEST Data

The main application requests location information by sending an HTTP GET request to the microservice.

**Request Information**

| Property | Value |
|---|---|
| HTTP Method | GET |
| Endpoint | `http://localhost:5001/zip` |
| Required Parameter | `zip` |
| Parameter Type | String |
| Expected Input | Five-digit US ZIP code |
| Response Format | JSON |

### Example Request

```python
import requests

def get_zip_code(user_input):
    url = "http://localhost:5001/zip"

    params = {
        "zip": user_input
    }

    try:
        response = requests.get(
            url, params=params, timeout=10
        )

        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print(f"ZIP microservice error: {error}")
        return None
```

### Example Function Call

```python
zip_data = get_zip_code("90210")
```

This sends the following HTTP GET request:

```http
GET http://localhost:5001/zip?zip=90210
```

The microservice receives the ZIP code using Flask's `request.args.get("zip")` method.

It then sends an HTTP request to the external API:

```text
https://api.zippopotam.us/us/90210
```

## 3. How to RECEIVE Data

The microservice receives JSON data from Zippopotam.us, extracts the relevant location information, and returns a simplified JSON response to the main application.

### Example JSON Response

```json
{
    "zip": "35073",
    "city": "Graysville",
    "state": "Alabama"
}
```

### Example Code for Receiving Data

The main application receives the response by calling `response.json()`, which converts the JSON response into a Python dictionary.

```python
zip_data = get_zip_code("35073")

if zip_data:
    if "error" in zip_data:
        print(zip_data["error"])
    else:
        print(f"ZIP Code: {zip_data['zip']}")
        print(f"City: {zip_data['city']}")
        print(f"State: {zip_data['state']}")
```

### Expected Output

```text
ZIP Code: 35073
City: Graysville
State: Alabama
```

### Error Handling

The microservice should return an error response when a ZIP code is missing, invalid, or cannot be retrieved.

Example error response:

```json
{
    "error": "ZIP code not found"
}
```

The main application should check for HTTP errors and handle unsuccessful requests appropriately.

## 4. UML Sequence Diagram

The following UML sequence diagram illustrates how the main application communicates with the ZIP code microservice and the external Zippopotam.us API.

```mermaid
sequenceDiagram
    participant User
    participant Main as main.py
    participant Zip as zip_service.py
    participant API as Zippopotam.us

    User->>Main: Enter ZIP code
    Main->>Zip: GET request with ZIP code
    Zip->>API: Request location using ZIP
    API-->>Zip: Return JSON data
    Zip->>Zip: Get city and state
    Zip-->>Main: Return ZIP, city, and state
    Main-->>User: Display location information
```

### Sequence Diagram Explanation

1. The user enters a ZIP code into the main Python application.
2. The main application calls `get_zip_code()` with the ZIP code as a string.
3. The function sends an HTTP GET request to the ZIP code microservice.
4. The microservice retrieves the ZIP code from the request parameters.
5. The microservice sends an HTTP GET request to Zippopotam.us.
6. The external API returns location information in JSON format.
7. The microservice extracts the ZIP code, city, and state.
8. The microservice sends the simplified JSON response to the main application.
9. The main application parses the response and displays the location information to the user.

## 5. Testing the Microservice

Start the microservice in one terminal:

```bash
python microservices/zip_service.py
```

Open a second terminal and run:

```bash
python test_zip_service.py
```

The test file verifies that the microservice can process valid ZIP codes, handle invalid or missing ZIP codes, and preserve leading zeros.

The microservice can also be tested by entering the following URL in a browser:

```text
http://localhost:5001/zip?zip=90210
```

A successful request returns JSON containing the ZIP code, city, and state.

## 6. Communication Summary

| Component | Description |
|---|---|
| Main Application | Sends ZIP code requests and receives JSON responses |
| ZIP Microservice | Processes requests and communicates with the external API |
| External API | Zippopotam.us |
| Communication Protocol | HTTP |
| Request Method | GET |
| Request Data | ZIP code string |
| Response Data | JSON containing ZIP, city, and state |
| Microservice Port | 5001 |

The ZIP code microservice operates independently of the main application. Any Python application capable of sending HTTP GET requests can use the service without needing to know how the external API is implemented.