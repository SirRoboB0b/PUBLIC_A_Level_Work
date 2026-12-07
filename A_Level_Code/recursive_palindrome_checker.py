def check_palindrome(phrase):
    stripped_phrase = phrase.lower()
    stripped_phrase = stripped_phrase.replace(" ", "")
    if len(stripped_phrase) > 1:
        if stripped_phrase[0] != stripped_phrase[-1]:
            return False
        else:
            return check_palindrome(stripped_phrase[1:-1])
    else:
        return True

print(check_palindrome("Never odd or even")) #Expected: True, Got: True

print(check_palindrome("Recursion")) #Expected: False, Got: False


def halve(n):
    print(n)
    return halve(n//2) if n > 1 else n
