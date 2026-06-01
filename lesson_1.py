print("Welcome to the Username and Password Creeation Program!")
age = int(input("Enter your age: "))

if age < 18:
    pc = input("Do you have parental consent? (yes/no): ").strip().lower()
    if pc != "yes":
        print("You must have parental consent to create an account. Exiting the program.")
        exit()
    elif pc == "yes":
        consent = True
        print("Parental consent received. You can proceed with account creation.")

if age >= 18 or (age < 18 and consent):
    username = input("Create a username (Exactly 7 Characters): ")
    if len(username) != 7:
        print("Username must be exactly 7 characters long. Exiting the program.")
        exit()
    else: 
        valid_name = True
        print("Username is valid.")

if valid_name:
    password = input("Create a password (At least 10 characters, the first character must be upper case): ")
    if len(password) < 10:
        print("Password must be atleast 10 characters long. Exiting the program.")
        exit()
    elif not password[0].isupper():
        print("The first character of the password must be anuppercase letter. Exiting the program.")
        exit()
    else:
        print("Password is valid.")

print("Account created successfully!")
print(f"Your username is: {username}")
print(f"Your password is: {password}")


