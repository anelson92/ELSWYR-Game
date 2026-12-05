import requests

def test_zip_service():
    # Microservice endpoint
    url = "http://localhost:5001/zip"

    # ZIP code to test
    params = {
        "zip": "00000"
    }

    try:
        # Send HTTP GET request
        response = requests.get(
            url, params=params, timeout=10
        )

        response.raise_for_status()

        # Receive JSON response
        data = response.json()

        # Display returned data
        print(f"ZIP Code: {data['zip']}")
        print(f"City: {data['city']}")
        print(f"State: {data['state']}")

    except requests.RequestException as error:
        print(f"Test failed: {error}")

if __name__ == "__main__":
    test_zip_service()
