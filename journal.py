import datetime
import random
import bcrypt
import getpass
import os
import sys

def journal_updater():

    # Check for file availability
    try:

        # Return content of file as a string 
        with open("journal.txt", "r") as f:
            entries = f.readlines()
    except FileNotFoundError:

        # If no file, create new file with date as header
        with open("journal.txt", "a") as f:
            header = datetime.datetime.now().strftime("%B %d, %Y")
            f.write(f"=== {header} ===\n")
            return

    # append all of YYYY-MM-DD into a list
    new_list = [] 
    for entry in entries:
        formatted = entry[:10]
        new_list.append(formatted)
    
    # find index of all first occurence 
    first_occurence_dict = {}
    for i, f_date in enumerate(new_list):
        if f_date not in first_occurence_dict:
            first_occurence_dict[f_date] = i
    reverse_first_occurence_list = sorted(first_occurence_dict.items(), reverse=True)

    # iterate through dictionary, .strptime().strftime(%B %d, %Y) the key,        
    for date, i in reverse_first_occurence_list:

        # Convert date into a datetime object using strptime
        date_obj = datetime.datetime.strptime(date, "%Y-%m-%d")

        # Create a new header with date_obj in chosen string format
        new_date = f"=== {date_obj.strftime('%B %d, %Y')} ==="

        # insert header from the last index to the first
        entries.insert(i, new_date + '\n')
    
    # Write a new journal txt with open()
    with open("journal.txt", "w") as f:
        f.writelines(entries)
    print("Journal has been updated!")
                                         
def reset_password():

    # Input a new password and encode to byte
    new_pwd = getpass.getpass("Enter new password: ")
    password = new_pwd.encode()

    # Create a Salt for added security
    salt = bcrypt.gensalt()

    # Create a hash value with password + salt
    hashed = bcrypt.hashpw(password, salt)

    # Update .password with new password
    with open(".password", "w") as f:
        f.write(f"{new_pwd} - {hashed.decode("utf-8")}")
    print("Password successfully updated!")
 
def password_maker():

    # Create a Password to hash
    user_pwd = getpass.getpass("Create a password: ")
    password = user_pwd.encode()

    # Generate Salt
    salt = bcrypt.gensalt()

    # Hashing Password
    hashed = bcrypt.hashpw(password=password, salt=salt)

    # store Hashed in .password file
    with open(".password", "w") as f:
        f.write(f"{user_pwd} - {hashed.decode("utf-8")}")
    print("Password successfully created")

def verify_password():
    
    # Obtain password and Hash as a string
    with open(".password", "r") as f:
        text = f.readline()
        password, hash = text.split(" - ") 

    # Ask user for password, verify using bcrypt.checkpwd() with a for loop for 5 times
    n = 0
    for _ in range(5):
        n = n  + 1
        inp_password = getpass.getpass("Enter Password: ")
        byt_password = inp_password.encode()
        if bcrypt.checkpw(byt_password, hash.encode()):
            print("Login Successful!")
            return True 
        else:
            print(f"Incorrect password, please try again. (Attempt: {n}/5)")
            continue
    return False

def guiding_questions():

    # Guiding questions when prompt to write in journal
    personal_quotes = """
    What did you eat today?
    How many new people did you meet today?
    How was your day?
    What was one Awesome/Not awesome experience today?
    How are you feeling today?
    """.splitlines()

    gym_quotes = """
    Did you workout today? If so, how was your workout session today?
    What exercises did you do today? How intense was the training?
    Do you think you can increase reps/weight/intensity next session? Why/Why not?
    How has your nutrition/sleep been? NOTE: Both are crucial in ensuring progress!
    How has your form been? Are you experiencing any unnecessary pain? 
    What is your goal? What is the final product and how are you working towards it?
    """.splitlines()

    work_school_quotes = """
    How was Work/School today?
    Did you quarrel with your work/schoolmates today? What was it about?
    Describe one good/bad experience at work/school today
    Did you manage to understand the topics being taught in school today?
    Did you manage to meet deadlines? What can be done better?
    Did you remember to take a break today? If not, describe why
    Are you happy with school/work?
    """.splitlines()

    # Ask for genre of guiding question
    while True:
        print("\n=== What kind of entry are you planning to write today? ===")
        print("1. Personal")
        print("2. Gym")
        print("3. Work/School")
        print("4. Go back")
        choice = input("Enter choice (1-3): ")

    # Show corresponding guiding question to choice
        if choice == "1":
            print(f"\n=== Guiding Question: {random.choice(personal_quotes).strip()} ===")
            break
        elif choice == "2":
            print(f"\n=== Guiding Question: {random.choice(gym_quotes).strip()} ===")
            break
        elif choice == "3":
            print(f"\n=== Guiding Question: {random.choice(work_school_quotes).strip()} ===")
            break
        elif choice == "4":
            break
        else:
            print("\n=== Invalid input. Please try again! ===")
    return

def add_entry():
        
    # Get current date and time
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Prompt for entry input     
    entry = input(f"Please type in your entry: \n")

    # Save the entry to a file
    with open("journal.txt", "a") as file:
        file.write(f"{date} - {entry}\n")
    print("Entry saved.")

def view_entries_between():pass

def view_entries_by_tag():pass

def view_specific_entry():pass

def view_all_entries():

    # Check if journal.txt exists, raise error if not found
    try:
        with open("journal.txt", "r") as file:
            entries = file.readlines()
            if entries:
                for entry in entries:
                    print(entry.strip())
            else:
                print("No entries yet.")
    except FileNotFoundError:
        print("No journal file found. Start writing some entries!")

def delete_entry():
    chosen_entry = input("Please input time of file to be deleted. (YYYY-MM-DD HH:MM:SS)")

    try:
        with open("journal.txt", "r") as file:
            entries = file.readlines()

            new_entries = []
            entry_deleted = False
            
            for entry in entries:
                if chosen_entry in entry:
                    entry_deleted = True
                else:
                    new_entries.append(entry)

        if entry_deleted:
            with open("journal.txt", "w") as file:
                file.writelines(new_entries)
            print ("Entry has been deleted.")
        
        else:
            print("Entry not found")
            
    except FileNotFoundError:
        print("No journal file found. Start writing some entries!")

def edit_entry():
    chosen_entry = input("Please input time of file to be edited. (YYYY-MM-DD HH:MM:SS)")

    try:
        with open("journal.txt", "r") as file:
            entries = file.readlines()

            edited_entry = False

            for entry in entries:
                if chosen_entry in entry:
                    edited_entry = True
                    index = entries.index(entry)
                    timestamp = entry[:19]
                    edited_text = input("Please enter the edited text!\n")
                    entries[index] = f"{timestamp}(EDITED) - {edited_text}"
                
        if edited_entry:
            with open("journal.txt", "w") as file:
                file.writelines(entries)
            print("Entry has been updated!")
        else:
            print("Entry not found!")

    except FileNotFoundError:
        print("No journal file found. Start writing some entries!")
        
    

def main(): 
    if not os.path.exists(".password"):
        password_maker()
        sys.exit("Please rerun program!")
    elif os.path.exists(".password"):
        if verify_password():
            journal_updater()
            while True:
                print("\n=== CLI Journal ===")
                print("1. Add Entry")
                print("2. View Entries")
                print("3. Delete Entry")
                print("4. Edit Entry")
                print("5. Reset Password")
                print("6. Guiding Questions")
                print("7. Exit")
                choice = input("Choose an option: ")

                if choice == "1":
                    add_entry()
                elif choice == "2":
                    view_all_entries()
                elif choice == "3":
                    delete_entry()
                elif choice == "4":
                    edit_entry()
                elif choice == "5":
                    reset_password()
                elif choice == "6":
                    guiding_questions()
                elif choice == "7":
                    sys.exit("=== Goodbye! ===")
                else:
                    print("Invalid option, try again.")
        else:
            sys.exit("Incorrect Password. Terminating program...")


if __name__ == "__main__":
    main()