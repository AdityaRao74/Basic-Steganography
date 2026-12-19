message = input("Enter secret message: ")

key = 5

encrypted = ""

for char in message:
    encrypted += chr(ord(char) ^ key)

print("Original  =", message)
print("Encrypted =", encrypted)                            v                                    vvvvvvvvvvvvvvvv b