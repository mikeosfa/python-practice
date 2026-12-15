alphabet = "abcdefghijklmnopqrstuvwxyz"
shift = -4


def encrypt(text, shift):
    encrypted_text = ""

    for char in text:
        if char.lower() in alphabet:
            index = (alphabet.index(char.lower()) + shift) % len(alphabet)
            new_char = alphabet[index]
            if char.isupper():
                new_char = new_char.upper()
            encrypted_text += new_char
        else:
            encrypted_text += char

    return encrypted_text

input_text = input("Enter text to encrypt: ")
encrypted_text = encrypt(input_text, shift)
print("Encrypted text:", encrypted_text)