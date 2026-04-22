import os
import time
from functions import data   
from functions import users
from functions import statistic  

def program_menu():
    print("=====================")
    print("e - exit")
    print("w - add user")
    print("r - data inf (all)")
    print("t - edit grade")
    print("f - find user")
    print("d - delete user")
    print("s - statistics")
    print("n - update info")
    print("======================")

def main():
    loaded_data = data.read_data()
    
    while True:
        program_menu()
        inp = input("- ").lower().strip()

        if inp == "e":
            print("The program has finished running")
            data.save_data(loaded_data)
            break

        elif inp == "w":
            new_user = users.add_new_user(loaded_data)
            loaded_data.append(new_user)
            data.save_data(loaded_data)

        elif inp == "r":
            data.print_all_data(loaded_data)

        elif inp == "t":
            users.add_or_removegrades(loaded_data)
            data.save_data(loaded_data)
            print("Grades updated and saved")

        elif inp == "f":
            uid_str = input("Enter ID to find: ")
            if uid_str.isdigit():
                uid = int(uid_str)
                user = users.find_user_by_id(loaded_data, uid)
                data.show_one_user(user)
            else:
                print("Invalid ID format")

        elif inp == "d":
            uid_str = input("Enter ID to delete: ")
            if uid_str.isdigit():
                uid = int(uid_str)
                success = users.delete_user_by_id(loaded_data, uid)
                if success:
                    print("User deleted")
                    data.save_data(loaded_data)
                else:
                    print("User not found")

        elif inp == "s":
            print("1. Your average | 2. Subject average (all)")
            stat_choice = input("Choice: ")
            if stat_choice == "1":
                uid_str = input("Enter ID: ")
                if uid_str.isdigit():
                    uid = int(uid_str)
                    user = users.find_user_by_id(loaded_data, uid)
                    if user:
                        avg = statistic.overall_average_for_user(user)
                        print(f"Average: {avg}")
                    else:
                        print("User not found")
            elif stat_choice == "2":
                sub = input("Subject (mathematics/polish/english): ")
                avg = statistic.subject_average_for_all_users(loaded_data, sub)
                print(f"Global average for {sub}: {avg}")

        elif inp == "n":
            uid_str = input("Enter ID to update: ")
            if uid_str.isdigit():
                uid = int(uid_str)
                print("1. Name | 2. Surname | 3. Birth date")
                up_choice = input("What to change?: ")
                new_val = input("Enter new value: ")
                
                success = False
                if up_choice == "1":
                    success = users.update_user_name(loaded_data, uid, new_val)
                elif up_choice == "2":
                    success = users.update_user_surname(loaded_data, uid, new_val)
                elif up_choice == "3":
                    success = users.update_user_birth_date(loaded_data, uid, new_val)
                
                if success:
                    data.save_data(loaded_data)
                    print("Data updated")
                else:
                    print("Update failed (user not found)")

        else:
            os.system("cls" if os.name == "nt" else "clear")
            print("There is no such command")
            time.sleep(1)

if __name__ == "__main__":
    main()