username = input("Enter username: ")

if username.strip() == "":
    print("Invalid username: Username cannot be empty or contain only spaces.")

elif len(username) < 5:
    print("Invalid username: Minimum 5 characters required.")

elif username.lower() == "admin":
    print("Invalid username: Admin is a restricted username.")

else:
    print("Valid username.")