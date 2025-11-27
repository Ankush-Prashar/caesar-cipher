print("------ Caesar Cipher Program ------")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

encrypted = ""

for char in message:
    if char.isalpha():
        if char.isupper():
            start = ord('A')
        else:
            start = ord('a')
        new_char = chr((ord(char) - start + shift) % 26 + start)
        encrypted += new_char
    else:
        encrypted += char

print("\nEncrypted Message:", encrypted)

decrypted = ""

for char in encrypted:
    if char.isalpha():
        if char.isupper():
            start = ord('A')
        else:
            start = ord('a')
        new_char = chr((ord(char) - start - shift) % 26 + start)
        decrypted += new_char
    else:
        decrypted += char

print("Decrypted Message:", decrypted)