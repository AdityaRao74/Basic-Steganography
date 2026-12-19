from PIL import Image

image_name = input("Enter image filename: ")
image = Image.open(image_name)
pixels = image.load()

width, height = image.size

binary = ""

# Image ke pixels se bits read karo
for y in range(height):
    for x in range(width):

        r, g, b = pixels[x, y]

        binary += str(r & 1)
        binary += str(g & 1)
        binary += str(b & 1)

        # Pehle 8 bits se encrypted message ki length milegi
        if len(binary) >= 8:
            break

    if len(binary) >= 8:
        break

length = int(binary[:8], 2)

print("Encrypted length =", length)

# Ab jitne bits message ke liye chahiye,
# utne hi pixels dobara read karo

binary = ""

required_bits = 8 + length * 8

for y in range(height):
    for x in range(width):

        r, g, b = pixels[x, y]

        binary += str(r & 1)
        binary += str(g & 1)
        binary += str(b & 1)

        if len(binary) >= required_bits:
            break

    if len(binary) >= required_bits:
        break

message_binary = binary[8:required_bits]

encrypted = ""

for i in range(0, len(message_binary), 8):
    byte = message_binary[i:i + 8]
    encrypted += chr(int(byte, 2))

print("Encrypted =", encrypted)

# Decryption
key = int(input("Enter decryption key: "))

decrypted = ""

for char in encrypted:
    decrypted += chr(ord(char) ^ key)

print("Secret message =", decrypted)