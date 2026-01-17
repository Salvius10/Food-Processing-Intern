import Crypto
from Crypto.Cipher import AES
import Crypto.Random
import random
import string


class Encryption_algorithm:
    def __init__(self, data=None, key=None):
        self.data = data
        if not key:
            key = "".join(random.choices(string.digits + string.ascii_uppercase + string.ascii_lowercase, k=16))
            key = key.encode()
        self.key = key

    def pad(self, s):
        return s + b"\0" * (AES.block_size - len(s) % AES.block_size)

    def encrypt(self):
        if type(self.data) == str:
            self.data = bytes(self.data, 'utf-8')
        message = self.pad(self.data)
        iv = Crypto.Random.new().read(AES.block_size)
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        return iv + cipher.encrypt(message)

    def encrypt_file(self, file_name):
        with open(file_name, 'rb') as fo:
            self.data = fo.read()
        enc = self.encrypt()
        with open(file_name + ".enc", 'wb') as fo:
            fo.write(enc)

    def decrypt(self):
        iv = self.data[:AES.block_size]
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        plaintext = cipher.decrypt(self.data[AES.block_size:])
        return plaintext.rstrip(b"\0")

    def decrypt_file(self, file_name):
        with open(file_name, 'rb') as fo:
            self.data = fo.read()
        dec = self.decrypt()
        with open(file_name[:-4], 'wb') as fo:
            fo.write(dec)

    def get_key(self):
        return self.key.decode()


# data encryption
# data = Encryption_algorithm(data='karthick')
# print(data.encrypt())
# print(data.get_key())

# data decryption
# data1 = Encryption_algorithm(data=b'~f\xf4\xb7u\xbeb\xc6\xbe_\x9b\x9d=\xa7\x8fd\xb0wt[\xdc\xe0\xb9\xe2\xde/?}%}\xe7\x9f', key='ZvYAKmRhDrgzNjxm'.encode())
# print(data1.decrypt().decode())


# file encryption
data = Encryption_algorithm()
r = data.encrypt_file('new.txt')
print(r)
print(data.get_key())


# file decryption
# data = Encryption_algorithm(key='6YXMCSUVYqAp1yFG'.encode())
# data.decrypt_file('new.txt.enc')
# print(data.get_key())

# requirements
# pycryptodome
