key_length = int(input("Enter your key length: "))

key_mapping = {i : int(input(f"Enter the key value for position {i}: ")) for i in range(key_length)}

text = input("Enter the text to decipher: ")

text_split = list(text.split())

translated_text = "".join(phrase[key_mapping[i]] for phrase in text_split for i in range(len(phrase)))

print(translated_text)