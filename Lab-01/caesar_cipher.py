def caesar_cipher(text, key):
    result = ""
    for char in text:
        if char.isupper():
            result += chr(((ord(char) - 65) + key) % 26 + 65)

        elif char.islower():
            result += chr(((ord(char) - 97) + key) % 26 + 97)
        else:
            result += char
    return result
original=input("input original message:")
key=int(input("input key"))

encryption = caesar_cipher(original, key)
decryption = caesar_cipher(encryption, -key)

print(f"Original Message: {original}")
print(f"Encrypted Message: {encryption}")
print(f"Decrypted Message: {decryption}")