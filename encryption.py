from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

def encrypt_image(input_path, output_path):
    # Generate random 32-byte key
    key = AESGCM.generate_key(bit_length=256)
    aesgcm = AESGCM(key)

    # Generate random nonce
    nonce = os.urandom(12)

    # Read image as bytes
    with open(input_path, "rb") as f:
        data = f.read()

    # Encrypt data
    encrypted = aesgcm.encrypt(nonce, data, None)

    # Save encrypted file
    with open(output_path, "wb") as f:
        f.write(nonce + encrypted)

    print("Image encrypted successfully!")
    return key  # Return key for later decryption
def decrypt_image(encrypted_path, output_path, key):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM

    aesgcm = AESGCM(key)

    with open(encrypted_path, "rb") as f:
        data = f.read()

    nonce = data[:12]
    encrypted = data[12:]

    decrypted = aesgcm.decrypt(nonce, encrypted, None)

    with open(output_path, "wb") as f:
        f.write(decrypted)

    print("Image decrypted successfully!")

