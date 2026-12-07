letter_list = []

for i in range(5):
    letter_list.append(ord(input("Enter a letter: ").lower()))

print(f"The biggest letter is {chr(max(letter_list))}")
print(f"The smallest letter is {chr(min(letter_list))}")

