from cryptography.fernet import Fernet

def generate_key():
    key = Fernet.generate_key()
    with open("secret.key","wb") as key_file:
        key_file.write(key)

def load_key():
    return open("secret.key","rb").read()

def encrypt_file(filename):
    key=load_key()
    fernet=Fernet(key)

    with open(filename,"rb") as file:
        data=file.read()

    encrypted=fernet.encrypt(data)

    with open(filename+".enc","wb") as file:
        file.write(encrypted)

def decrypt_file(filename):
    key=load_key()
    fernet=Fernet(key)

    with open(filename,"rb") as file:
        encrypted=file.read()

    decrypted=fernet.decrypt(encrypted)

    with open("sample_decrypted.txt","wb") as file:
        file.write(decrypted)

generate_key()
encrypt_file("sample.txt")
decrypt_file("sample.txt.enc")

print("Encryption Completed")
print("Decryption Completed")
