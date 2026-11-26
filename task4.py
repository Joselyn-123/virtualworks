
from cryptography.fernet import Fernet

# Generate encryption key
key = Fernet.generate_key()
cipher = Fernet(key)

# Read file content
filename = input("Enter file name: ")

with open(filename, "rb") as file:
    data = file.read()

# Encrypt file content
encrypted_data = cipher.encrypt(data)

with open(filename + ".encrypted", "wb") as file:
    file.write(encrypted_data)

print("File encrypted successfully!")

# Decrypt file content
decrypted_data = cipher.decrypt(encrypted_data)

with open(filename + ".restored", "wb") as file:
    file.write(decrypted_data)

print("File restored successfully!")

# Save encryption key
with open("secret.key", "wb") as file:
    file.write(key)

print("Encryption key saved successfully!")
