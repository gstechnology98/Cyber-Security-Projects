from Crypto.Cipher import AES 
from Crypto.Random import get_random_bytes
import base64
from hashlib import sha256

def pad(text):
    pad_len = 16 - (len(text) % 16)
    return text + chr(pad_len) * pad_len

def unpad(text):
    pad_len = ord(text[-1])
    return text[:-pad_len]

def encrypted_aes(plain_text, key):
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    encrypted = cipher.encrypt(pad(plain_text).encode('utf-8'))
    return base64.b64encode(iv + encrypted).decode('utf-8')

def descrypted_aes(encrypted_text, key):
    try:
        descrypted_data = base64.b64decode(encrypted_text)
        iv = descrypted_data[:16]
        encrypted_message = descrypted_data[16:]
        cipher = AES.new(key, AES.MODE_CBC, iv)
        descrypted = cipher.decrypt(encrypted_message).decode('utf-8')
        return unpad(descrypted)
    except Exception:
        return None



if __name__ == "__main__":
    password = "mysecurepassword"
    key = sha256(password.encode()).digest()
    user_input = input("\nEnter an message to encrypted or descrypted: ")

    descrypted_message = descrypted_aes(user_input, key)
    if descrypted_message is not None:
        print("\n Descrypted message: ", descrypted_message)

    else:
        encrypted_message = encrypted_aes(user_input, key)
        print("\n Encrypted Message: ", encrypted_message)