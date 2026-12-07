is_weekday = int(input("Enter day of the week (1-7): ")) <= 5
has_card = input("Do you have a card? (y/n): ").lower() == "y"
is_student = input("What is your role? (student/staff): ").lower() == "student"
hour = int(input("Enter time (0-24): "))
is_staff = not is_student

if is_staff and hour >= 7 and hour < 21 and has_card:
    print("Granted")
elif is_student and has_card and is_weekday and hour >= 8 and hour < 18:
    print("Granted")
elif is_student and has_card and (not is_weekday) and hour >=8 and hour < 16:
    print("Granted")
else:
    print("Denied")
