from random import randint

number = int(input("Enter any integer: "))

def n_o_o_e(n : int) -> str:
    tracker = 0

    for i in range(n):
        if i % 2 == 0:
            tracker += 1
        else:
            tracker -= 1

    if tracker == 0:
        return "Even"
    else:
        return "Odd"

print(n_o_o_e(number))

for i in range(int(input("Enter the number of tests you want to perform: "))):
    chosen = randint(0,100)
    print(chosen)
    print(n_o_o_e(chosen))