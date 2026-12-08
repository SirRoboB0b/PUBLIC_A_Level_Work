school = ["AAAA", "BBBB", "CCCC", "DDDD"]
medal = [4,7,1,3]
choice = 0
while choice > -1:
    choice = int(input(f"Enter your choice (0-{len(school)-1}): "))
    if choice >= 0 and choice < len(school):
        medals = int(input("How many medals does this school have? "))
        medal[choice] = medals
    else:
        if choice == -1:
            pass
        else:
            print(f"Invalid school number {choice} entered! Please try again.")
else:
    for sch in school:
        print(f"{school.index(sch)} {sch} {medal[school.index(sch)]}")



