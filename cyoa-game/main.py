import sys
import time
import keyboard
import requests
import os

from room_manager import load_room
from game_menu import open_menu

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

## starting room 
current_room = "entrance"

while True:
    
    room = load_room(current_room)

    teletype_print(f"\n--- {room['name']} ---")
    teletype_print(room["description"])

    for index, choice in enumerate(room["choices"], start = 1):
        teletype_print(f"{index}. {choice['text']}")

    selection = input("\nChoose an option or press M for menu: ").strip().lower()

    if selection == "m":
        restart_requested = open_menu()

        if restart_requested:
            current_room = "entrance"

        continue

    if not selection.isdigit():
        teletype_print("Please enter a number or M for menu.")
        continue

    choice_index = int(selection) - 1

    if choice_index < 0 or choice_index >= len(room["choices"]):
        teletype_print("Invalid choice.")
        continue

    choice = room["choices"][choice_index]

    if "next_room" in choice:
        current_room = choice["next_room"]

    elif "action" in choice:
        teletype_print(f"Action selected: {choice['action']}")


    # validate numerical input
    if not selection.isdigit():
        print("Invalid selection. Please try again.")
        continue

    choice_index = int(selection) - 1

