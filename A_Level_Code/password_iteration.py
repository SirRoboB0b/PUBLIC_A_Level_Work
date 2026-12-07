PASSWORD = "Tues1212"
input_password = ""
attempts = 0

while attempts <= 3:
    input_password = input("Enter your password: ")
    if input_password == PASSWORD:
        print("Password accepted")
        break
    else:
        print("Password rejected")
        attempts += 1