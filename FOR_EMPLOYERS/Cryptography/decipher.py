text = input("Enter the text: ").lower()
text = list(text.split())

translation_dict = {0:1, 1:3, 2:4, 3:0, 4:2}

translated_text = "".join(phrase[translation_dict[i]] for phrase in text for i in range(len(phrase)))

print(translated_text)

#I am JOHN list-comprehension