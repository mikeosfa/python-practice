def remove_vowel(string_):
    new_string=""
    for letter in string_:
        if letter not in ("a","e","i","o","u"):
            new_string = new_string + letter
    return new_string
print(remove_vowel("Hello"))
