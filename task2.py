from PIL import Image

# Encrypt Image
def encrypt_image(input_image, output_image, key):
    image = Image.open(input_image)
    pixels = image.load()

    width, height = image.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[x, y] = (r, g, b)

    image.save(output_image)
    print("Image Encrypted Successfully!")


# Decrypt Image
def decrypt_image(input_image, output_image, key):
    image = Image.open(input_image)
    pixels = image.load()

    width, height = image.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[x, y] = (r, g, b)

    image.save(output_image)
    print("Image Decrypted Successfully!")


print("===== Image Encryption Tool =====")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Enter your choice (1 or 2): ")

image_path = input("Enter image file name (example: image.jpg): ")
key = int(input("Enter secret key (0-255): "))

if choice == "1":
    encrypt_image(image_path, "encrypted_image.png", key)

elif choice == "2":
    decrypt_image(image_path, "decrypted_image.png", key)

else:
    print("Invalid Choice!")