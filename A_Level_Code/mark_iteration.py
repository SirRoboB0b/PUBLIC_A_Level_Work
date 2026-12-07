mark = -1
valid = False

for i in range(3):
    mark = int(input("Enter a mark between 0 and 100: "))
    if 0 <= mark <= 100:
        valid = True
        break
else:
    print("Rejected")

if valid:
    print("Accepted")
    print(mark)