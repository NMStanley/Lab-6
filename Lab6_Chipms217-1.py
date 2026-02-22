
users = {
    "Juliette": "S3curePass!",
    "admin": "Admin123",
    "chipms217": "Pa$$word",
    "guest": "guest"
}

username = input("Enter username: ")


if username not in users:
    print("User not found. Exiting.")
else:
    attempts = 3
    
    while attempts > 0:
        password = input("Enter password: ")
        
        
        if password == users[username]:

            if username == "guest":
                security_level = "Guest access"
            else:
                security_level = "Security Level 1"
            
            print(f"\nWelcome, {username}. You have {security_level}.")
            break
        else:
            attempts -= 1
            if attempts > 0:
                print("Access denied. Try again.")
                print(f"You have {attempts} attempts left.\n")
            else:
                print("Access denied. No attempts left. Exiting.")