from PIL import Image

image_name = input("Enter image filename: ")
image = Image.open(image_name)
width, height = image.size

capacity_bits = width * height * 3
capacity_bytes = capacity_bits // 8

print("Image size =", width, "x", height)
print("Capacity =", capacity_bytes, "bytes")

pixel = image.getpixel((0, 0))

r, g, b = pixel

print("R =", r)
print("G =", g)
print("B =", b)

print("R in binary =", format(r, "08b"))
print("LSB =", r & 1)
message = input("Enter secret message: ")

key = int(input("Enter encryption key: "))

encrypted = ""

for char in message:
    encrypted += chr(ord(char) ^ key)

print("Encrypted =", encrypted)
length = len(encrypted)

print("Encrypted length =", length)

length_binary = format(len(encrypted), "08b")

binary = length_binary + ''.join(format(ord(char), "08b") for char in encrypted)
required_bits = len(binary)

print("Required bits =", required_bits)
print("Available bits =", capacity_bits)

if required_bits > capacity_bits:
    print("Error: Message is too large for this image!")
    exit()

print("Message fits in the image.")

print("Message =", message)
print("Binary =", binary)
pixels = image.load()

bit_index = 0

for y in range(height):
    for x in range(width):

        if bit_index >= len(binary):
            break

        r, g, b = pixels[x, y]

        if bit_index < len(binary):
            r = (r & 254) | int(binary[bit_index])
            bit_index += 1

        if bit_index < len(binary):
            g = (g & 254) | int(binary[bit_index])
            bit_index += 1

        if bit_index < len(binary):
            b = (b & 254) | int(binary[bit_index])
            bit_index += 1

        pixels[x, y] = (r, g, b)

    if bit_index >= len(binary):
        break
output_name = input("Enter output filename: ")
image.save(output_name)

print("Message hidden successfully!")