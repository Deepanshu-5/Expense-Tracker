import json
from json import JSONDecodeError

file_path = "expense.json"

def load_data():
    try:
        with open(file_path, 'r') as f:
            expenses = json.load(f)
            print(f"Data loaded from {file_path}: {expenses}")
    except FileNotFoundError:
        print(f"File {file_path} not found. Starting with an empty dataset.")
        with open(file_path, 'w') as f:
            f.write('[]')
        expenses = []
    except JSONDecodeError as e:
        print("An error occurred while parsing the file:", e)
        expenses = []
    return expenses

def save_data(expenses):
    try:
        with open(file_path, 'w') as f:
            json.dump(expenses, f, indent=4)
            print(f"Data saved to {file_path}: {expenses}")
    except Exception as e:
        print("An error occurred while saving the file:", e)

