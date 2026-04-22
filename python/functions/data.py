import json

def save_data(data: list[dict]):
    with open("data.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
def read_data():
    try:
        with open("data.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
def print_all_data(data: list[dict]):
    for el in data:
        for k, v in el.items():
            print(f"{k} ----- {v}")
def show_one_user(user: dict) -> None:
    if user is not None:
        print("\n" + "="*20)
        print("USER DETAILS:")
        for k, v in user.items():
            print(f"{k} ----- {v}")
    else:
        print("User not found / does not exist")
def show_user_with_avg(user: dict, average: float):
    if user:
        print(f"User: {user['name']} {user['surname']} | Average: {average}")