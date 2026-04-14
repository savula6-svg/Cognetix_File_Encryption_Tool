from cryptography.fernet import Fernet

# SAVE KEY (important)
try:
    with open("key.key", "rb") as f:
        key = f.read()
except:
    key = Fernet.generate_key()
    with open("key.key", "wb") as f:
        f.write(key)

cipher = Fernet(key)

print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter choice: ")

if choice == "1":
    text = input("Enter text: ").encode()
    encrypted = cipher.encrypt(text)
    print("Encrypted:", encrypted.decode())

elif choice == "2":
    text = input("Enter encrypted text: ").encode()
    try:
        decrypted = cipher.decrypt(text)
        print("Decrypted:", decrypted.decode())
    except:
        print("Invalid data or key!")