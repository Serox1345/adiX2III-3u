
def average_math_for_user(user: dict) -> float | None:
    grades = user["grades mathematics"]
    if not grades:
        return None
    return sum(grades) / len(grades)

def average_polish_for_user(user: dict) -> float | None:
    grades = user["grades polish"]
    if not grades:
        return None
    return sum(grades) / len(grades)

def average_english_for_user(user: dict) -> float | None:
    grades = user["grades english"]
    if not grades:
        return None
    return sum(grades) / len(grades)

def overall_average_for_user(user: dict) -> float | None:
    all_grades = user["grades mathematics"] + user["grades polish"] + user["grades english"]
    if not all_grades:
        return None
    return sum(all_grades) / len(all_grades)
def best_student_in_subject(data: list[dict], subject: str) -> dict | None:
    best_student = None
    max_avg = -1.0
    
    key = f"grades {subject.lower()}"
    
    for user in data:
        grades = user.get(key, [])
        if grades:
            current_avg = sum(grades) / len(grades)
            if current_avg > max_avg:
                max_avg = current_avg
                best_student = user
    return best_student
def subject_average_for_all_users(data: list[dict], subject: str) -> float | None:
    total_sum = 0
    total_count = 0
    key = f"grades {subject.lower()}"
    
    for user in data:
        grades = user.get(key, [])
        total_sum += sum(grades)
        total_count += len(grades)       
    if total_count == 0:
        return None
    return total_sum / total_count