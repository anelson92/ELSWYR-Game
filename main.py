import sys
import time
import keyboard
import requests
import os
import json

from room_manager import load_room
from game_menu import open_menu
from pathlib import Path 

def teletype_print(text, delay =0.015):
        """Prints to the console character by char"""
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print() ## print a new line

print(f"\n---------------------------------------------------------------------------------------------------------------------------------------------------------------")
teletype_print("Welcome to ELSWYR: Every path leads somewhere. Not everywhere leads back. \n"
">> Follow the on screen instructions to play and [ press 'M' at any time for HELP or to RESTART ] \n"
">> Make your choices wisely...and look to the sky: it could save your life!", 
delay = 0.015)
print(f"\n---------------------------------------------------------------------------------------------------------------------------------------------------------------")

def get_zip_code(zip_code):
    """
    Requests city and state from the ZIP code microservice.
    """

    url = "http://localhost:5001/zip"

    params = {
        "zip": zip_code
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

def get_coordinates(zip_code):
    """
    Gets the users zip code and passes the lat/long to the weather microservice.
    """

    url = "http://localhost:5003/geocode"

    params = {
        "zip": zip_code
    }

    try:
        response = requests.get(
            url, params=params, timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as error:
        print(f"Geocoding microservice error: {error}")
        return None

def get_weather(latitude, longitude):
    """
    Requests weather information from the weather microservice using latitude and longitude
    """

    url = f"http://127.0.0.1:9000/points/{latitude},{longitude}"

    try:

        response = requests.get(url, timeout=15)

        response.raise_for_status()

        return response.json()

    except requests.RequestException as error:
        print(f"Weather microservice error: {error}")
        return None

def get_forecast(weather_data):
    """
    Retrieves the first hourly forecast period
    """

    try:
        forecast_url = weather_data["Hourly Forecast"]

        response = requests.get(
            forecast_url,
            headers={"User-Agent": "ELSWYR-Weather-App"},
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        forecast = data["properties"]["periods"][0]

        return {
            "conditions": forecast["shortForecast"]
        }

    except (requests.RequestException, KeyError, IndexError) as error:
        print(f"Forecast error: {error}")
        return None

def apply_weather_effect(room, weather_conditions):
    """
    Displays additional room descriptions based on the player's local weather conditions.
    """

    weather = weather_conditions.lower()

    weather_effects = room.get("weather effects", {})

    for condition, description in weather_effects.items():

        if condition.lower() in weather:

            teletype_print(description)

            break

def request_microservice(service, data):
    """
    Sends a request to a text-file microservice and waits for a response.
    """

    base_dir = Path(__file__).resolve().parent
    comm_dir = base_dir / "communication"

    comm_dir.mkdir(exist_ok=True)

    request_file = comm_dir / f"{service}_request.txt"
    response_file = comm_dir / f"{service}_response.txt"

    # remove previous response
    response_file.unlink(missing_ok=True)

    # send request
    temp_file = request_file.with_suffix(".tmp")
    temp_file.write_text(json.dumps(data))
    temp_file.replace(request_file)

    # wait for response
    start_time = time.monotonic()

    while not response_file.exists():

        if time.monotonic() - start_time > 5:

            print(f"{service} microservice timed out.")
            return None

        time.sleep(0.1)

    # receive response
    result = json.loads(response_file.read_text())

    response_file.unlink()

    return result

def add_item(item):

    return request_microservice("inventory", {
        "action": "add",
        "item": item
    })


def remove_item(item):

    return request_microservice("inventory", {
        "action": "remove",
        "item": item
    })


def view_inventory():

    result = request_microservice("inventory", {
        "action": "view"
    })

    if result is not None:

        teletype_print("\n--- INVENTORY ---")

        if result["inventory"]:

            for item in result["inventory"]:
                teletype_print(f"- {item}")

        else:

            teletype_print("Your inventory is empty.")

def random_encounter():
    """
    Allows a player to encounter creatures at random. 
    """

    result = request_microservice("encounter", {
        "action": "encounter"
    })

    if result and result.get("encounter"):

        creature = result["creature"]

        teletype_print(
            f"\nSomething moves in the shadows..."
        )

        teletype_print(
            f"You have encountered {creature}!"
        )

## begin communicating with the microservices
## get player's location
zip_code = input("Enter your ZIP code: ").strip()

zip_data = get_zip_code(zip_code)

# default weather conditions if services are unavailable
weather_conditions = "Unknown"
if zip_data and "error" not in zip_data:

    teletype_print(
        f"Location: {zip_data['city']}, {zip_data['state']}"
    )

    # retrieve geographic coordinates
    coordinates = get_coordinates(zip_code)

    if coordinates and "error" not in coordinates:

        latitude = coordinates["latitude"]
        longitude = coordinates["longitude"]

        # retrieve weather information
        weather_data = get_weather(latitude, longitude)

        if weather_data and "error" not in weather_data:

            forecast = get_forecast(weather_data)
else:
    teletype_print("Unable to retrieve location information.")


weather_data = get_weather(latitude, longitude)
if weather_data and "error" not in weather_data:

    forecast = get_forecast(weather_data)

    if forecast:

        weather_conditions = forecast["conditions"]

    else:
        print("Unable to retrieve forecast.")

else:
    print("Unable to retrieve weather data.")

teletype_print(f"Weather: {weather_conditions}")

## init game variables
current_room = "entrance"
room_history = []

## begins game
while True:
    
    room = load_room(current_room)

    teletype_print(f"\n--- {room['name']} ---")
    teletype_print(room["description"])
    
    # apply weather effects to the current room
    apply_weather_effect(room, weather_conditions)

    for index, choice in enumerate(room["choices"], start = 1):
        teletype_print(f"{index}. {choice['text']}")

    selection = input(
        "\nChoose an option [M: Menu | B: Go Back | I: Inventory]: ").strip().lower()

    if selection == "m":
        restart_requested = open_menu()

        if restart_requested:
            current_room = "entrance"

        continue

    if selection == "b":
        
        if room_history:
            current_room = room_history.pop()

        else:
            teletype_print("You cannot go back any further.")

        continue

    if selection == "i":

        view_inventory()

        input("\nPress Enter to continue...")

        continue

    if not selection.isdigit():
        teletype_print("Please enter a number or M for menu.")
        continue

    choice_index = int(selection) - 1

    if choice_index < 0 or choice_index >= len(room["choices"]):
        teletype_print("Invalid choice.")
        continue

    choice = room["choices"][choice_index]

    # collect an item if the choice contains one
    if "item" in choice:

        item = choice["item"]

        result = add_item(item)

        if result and item in result["inventory"]:
            teletype_print(f"\nYou collected: {item}")

        else:
            teletype_print("Unable to collect item.")
            continue

    if "next_room" in choice:

        room_history.append(current_room)
        current_room = choice["next_room"]

        random_encounter()

    # validate numerical input
    if not selection.isdigit():
        print("Invalid selection. Please try again.")
        continue

    choice_index = int(selection) - 1

