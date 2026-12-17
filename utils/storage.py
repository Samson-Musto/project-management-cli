import json
import os

# Save data to a JSON file
def save_data(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

# Load data from a JSON file
def load_data(filename):
    try:
        with open(filename, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []            