from random import randint

def generate_unique_id(data: list[dict]) -> int:
    lst_id = []
    for user in data:
        lst_id.append(user.get("id"))
    new_id = randint(1, 1000000)
    while new_id in lst_id:
        new_id = randint(1, 1000000)
    return new_id
def add_new_user(data: list[dict])-> dict:
    return {
        "id": generate_unique_id(data),
        "name": input("Enter name: ").strip().lower() or None,
        "surname":input("Enter surname: ").strip().lower() or None,
        "date of birth":input("date of birth: ").strip().lower() or None,
        "grades mathematics": [],
        "grades polish": [], 
        "grades english":[]        
    }        
def add_or_removegrades(data: list[dict]) -> None:
    user_id = int(input("Enter user ID: "))
    selected_user = None
    for user in data:
        if user["id"] == user_id:
            selected_user = user
            break
            
    if selected_user is None:
        print("User not found")
        return
    print(f"Modifying grades for: {selected_user['name']} {selected_user['surname']}")
    print("1. matematics 2. polish 3. english")
    subject_choice = input("Select subject (1-3):")

    if subject_choice == "1":
        current_list = selected_user["grades mathematics"]
    elif subject_choice == "2":
        current_list = selected_user["grades polish"]
    elif subject_choice == "3":
        current_list = selected_user["grades english"]
    else:
        print("invalid choice")
        return
    print(f"Current grades: {current_list}")
    print("1. Add 2. Remove 3. Edit")
    option = input("What do you want to do?: ")
    if option == "1":
        new_grade = float(input("Enter new grade: "))
        current_list.append(new_grade)   
    elif option == "2":
        grade_to_remove = float(input("Enter grade value to remove: "))
        if grade_to_remove in current_list:
            current_list.remove(grade_to_remove)
        else:
            print("Grade not found in list")
    elif option == "3":
        old_grade = float(input("Enter grade to change: "))
        if old_grade in current_list:
            position = current_list.index(old_grade)
            new_val = float(input("Enter new grade value: "))
            current_list[position] = new_val
        else:
            print("Grade not found")
def find_user_by_id(data: list[dict], user_id: int) -> dict | None:
    for user in data:
        if user["id"] == user_id:
            return user
    return None
def find_users_by_name(data: list[dict], name: str) -> list[dict]:
    results = []
    for user in data:
        if user["name"] == name.lower().strip():
            results.append(user)
    return results
def delete_user_by_id(data: list[dict], user_id: int) -> bool:
    for i in range(len(data)):
        if data[i]["id"] == user_id:
            data.pop(i)
            return True
    return False
def update_user_name(data: list[dict], user_id: int, new_name: str) -> bool:
    user = find_user_by_id(data, user_id)
    if user:
        user["name"] = new_name.lower().strip()
        return True
    return False
def update_user_surname(data: list[dict], user_id: int, new_surname: str) -> bool:
    user = find_user_by_id(data, user_id)
    if user:
        user["surname"] = new_surname.lower().strip()
        return True
    return False
def update_user_birth_date(data: list[dict], user_id: int, new_birth_date: str) -> bool:
    user = find_user_by_id(data, user_id)
    if user:
        user["date of birth"] = new_birth_date.strip()
        return True
    return False
def is_name_taken(data: list[dict], name: str, surname: str) -> bool:
    for user in data:
        if user["name"] == name.lower().strip() and user["surname"] == surname.lower().strip():
            return True
    return False
def show_one_user(user: dict) -> None:
    if user:
        print("-" * 20)
        for k, v in user.items():
            print(f"{k} ----- {v}")
        print("-" * 20)
    else:
        print("User does not exist")
def count_all_users(data: list[dict]) -> int:
    return len(data)
def count_users_with_missing_name(data: list[dict]) -> int:
    count = 0
    for user in data:
        if user["name"] is None or user["name"] == "":
            count += 1
    return count            