encrypted = "M`iij%Dalq|d"

key = 5

decrypted = ""

for char in encrypted:
    decrypted += chr(ord(char) ^ key)

print("Encrypted =", encrypted)
print("Decrypted =", decrypted)