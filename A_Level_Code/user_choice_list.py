import sys

name_list = ["EMPTY" for i in range(10)]

def choose(choice : int, l : list):
    while choice not in [1,2,3]:
        print("Invalid choice. Try again!")
        print("Enter your choice: ")
        print("1 - Add name")
        print("2 - Display list")
        print("3 - Quit")
        choice = int(input(">"))
    match choice:
        case 1:
            input_name(l)
        case 2:
            display_names(l)
        case 3:
            print("Program terminating...")
            sys.exit("Program terminated.")

def input_name(l : list):
    n = -1
    while n < 0 or n > 9:
        n = int(input("Enter the position to insert the name at (0-9): "))
    l[n] = input("Enter a name: ")

def display_names(l : list):
    l2 = [l[i] for i in range(len(l)) if l[i] != "EMPTY"]
    print(f"Names entered:")
    print("\n".join(l2))

for i in range(10):
    print("Enter your choice: ")
    print("1 - Add name")
    print("2 - Display list")
    print("3 - Quit")
    choose(int(input(">")), name_list)


