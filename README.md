# ELSWYR

*Every path leads somewhere. Not everywhere leads back.*

## Overview

ELSWYR is a terminal-based, choose-your-own-adventure game developed in Python. Players explore a mysterious world, make decisions that influence their journey, collect items, and encounter unpredictable creatures along the way.

The game incorporates real-world weather forecast information to dynamically alter the player's environment, creating a unique experience based on their geographic location.

This project was developed for coursework at OSU and demonstrates the implementation of a modular, microservice-based architecture.

## Features

- Interactive, choice-driven storytelling
- Modular room environments using JSON
- Dynamic weather-dependent room descriptions
- Geographic location identification using ZIP codes
- Randomized creature encounters
- Item collection and inventory management
- Room history and backtracking
- In-game help and restart functionality
- Animated, character-by-character terminal text

## Technologies Used

- Python
- JSON
- REST APIs
- HTTP communication
- Text-file communication
- Flask
- Requests
- National Weather Service API
- Zippopotamus

## Microservice Architecture

ELSWYR communicates with five independent microservices to provide additional functionality to the main application.

| Microservice | Description | Communication |
|---|---|---|
| ZIP Code | Retrieves the player's city and state from a ZIP code. | HTTP |
| Geocoding | Converts a ZIP code into latitude and longitude coordinates. | HTTP |
| Weather | Provides access to weather forecast information based on geographic coordinates. | HTTP |
| Inventory | Manages the collection, removal, and retrieval of player items. | JSON/Text files |
| Random Encounter | Determines whether a player encounters a randomly selected creature. | JSON/Text files |

Each microservice operates independently of the main application and communicates through a defined request and response process.

## Project Structure

```text
cyoa-game/
│
├── main.py
├── room_manager.py
├── game_menu.py
├── README.md
│
├── data/
│   └── rooms/
│       ├── entrance.json
│       ├── room_1.json
│       ├── room_2.json
│       ├── room_3.json
│       └── ending.json
│
├── microservices/
│   ├── inventory_service.py
│   └── encounter_service.py
│
└── communication/
    └── (Generated request and response files)
```

The communication directory is used to exchange data between the main application and the file-based microservices. Request and response files are generated automatically during gameplay.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd cyoa-game
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install requests keyboard console-menu flask
```

Additional dependencies may be required by the independently developed microservices.

### 4. Start the microservices

Each microservice must be running before starting the main application.

Start the ZIP code, geocoding, and weather microservices according to their respective setup instructions.

The following ports are used:

| Microservice | Port |
|---|---|
| ZIP Code | 5001 |
| Geocoding | 5003 |
| Weather | 9000 |

Open a separate terminal for the inventory microservice:

```bash
python microservices/inventory_service.py
```

Open another terminal for the random encounter microservice:

```bash
python microservices/encounter_service.py
```

### 5. Start the game

Once the microservices are running, open another terminal and execute:

```bash
python main.py
```

## How to Play

Upon starting the game, the player will be prompted to enter a valid five-digit ZIP code. The application uses this information to retrieve the player's location and weather forecast.

Players navigate the game by entering the number corresponding to their desired choice.

| Input | Action |
|---|---|
| Number | Select a gameplay option |
| M | Open the game menu |
| B | Return to the previous room |
| I | View collected inventory items |

Players should carefully consider their decisions, explore their surroundings, and pay attention to environmental changes throughout their adventure.

## Dynamic Weather System

ELSWYR uses geographic and weather information to dynamically modify the player's environment.

The application retrieves weather information through the following process:

1. The player enters a ZIP code.
2. The ZIP code microservice retrieves the associated city and state.
3. The geocoding microservice retrieves latitude and longitude coordinates.
4. The weather microservice provides access to forecast information.
5. The main application retrieves the hourly forecast conditions.
6. Room descriptions are modified based on matching weather conditions.

For example, a player entering the Marsh during a thunderstorm forecast may experience the following additional description:

> Thunder echoes across the marsh. Lightning illuminates the twisted trees, and the rising water makes each step increasingly treacherous.

Weather effects are defined independently within each room's JSON file, allowing additional weather-dependent environments to be implemented without modifying the main gameplay logic.

## Room Management

Rooms are stored as individual JSON files, allowing the game world to be easily expanded and maintained.

Each room contains an identifier, name, description, optional weather effects, and available player choices.

Example:

```json
{
    "id": "room_3",
    "name": "Marsh",
    "description": "You enter a mysterious marsh.",
    "weather effects": {
        "thunderstorm": "Thunder echoes across the marsh.",
        "rain": "The ground becomes increasingly muddy."
    },
    "choices": [
        {
            "text": "Collect the golden key and continue.",
            "item": "key",
            "next_room": "ending"
        }
    ]
}
```

Rooms are dynamically loaded by `room_manager.py` using their unique identifiers.

## Inventory System

The inventory microservice allows players to collect, remove, and view items throughout their adventure.

The main application sends JSON-formatted requests through text files.

Example request:

```json
{
    "action": "add",
    "item": "key"
}
```

Example response:

```json
{
    "inventory": ["key"]
}
```

Players can access their inventory at any time by entering `I` during gameplay.

## Random Encounter System

The random encounter microservice introduces unpredictability by determining whether a player encounters a creature while progressing through the game.

Example request:

```json
{
    "action": "encounter"
}
```

Example response:

```json
{
    "encounter": true,
    "creature": "Serina"
}
```

Under normal gameplay conditions, the encounter probability is 25%. This probability can be adjusted for testing and demonstration purposes.

## Software Design

ELSWYR was developed with the following software quality attributes in mind:

- **Modularity:** Game rooms and microservices are separated into independent components.
- **Maintainability:** Individual features can be modified without requiring extensive changes to the main application.
- **Scalability:** Additional rooms, items, creatures, and weather effects can be introduced as the game expands.
- **Usability:** Players interact with the game through straightforward terminal commands.
- **Reliability:** Microservice communication includes timeout handling and error reporting.
- **Replayability:** Random encounters, environmental changes, and player decisions contribute to varied gameplay experiences.

## Future Development

Potential future improvements include:

- Persistent save and load functionality
- Weather-dependent player choices
- Environmental hazards
- Creature interactions and combat
- Item-dependent story progression
- Multiple endings
- Expanded game environments
- Player health and status management
- Graphical user interface

## Author

Amanda Nelson

Oregon State University  
Computer Science  
CS361 — Software Engineering I

---

*Make your choices wisely...and look to the sky: it could save your life!*