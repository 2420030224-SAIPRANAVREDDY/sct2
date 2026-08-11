Image Encryption Tool using Pixel Manipulation
A lightweight Python application developed for performing basic image encryption and decryption using pixel-level mathematical operations and channel manipulation.

📌 Project Overview
This tool demonstrates fundamental cryptographic concepts applied to digital images. By manipulating individual pixel values, the visual contents of an image are scrambled into an unreadable state (encryption) and can be fully restored to their original form (decryption).

🚀 Features
Bitwise XOR Manipulation: Encrypts and decrypts images using an 8-bit numeric key (
0
–
255
). Applying the key twice restores the original image.
Pixel Inversion: Inverts the RGB channel values (
255
−
pixel
) to create a photo-negative effect.
Reversible / Lossless Operations: Ensures zero data loss when decrypting back to the original image.
🛠️ Technology Stack
Language: Python 3.x
Libraries:
Pillow (PIL) – For image loading, display, and export.
NumPy – For vectorised pixel array matrix calculations.
📦 Installation & Setup
Clone the repository:
git clone [https://github.com/YOUR_USERNAME/image_encrypter.git](https://github.com/YOUR_USERNAME/image_encrypter.git)
cd image_encrypter

