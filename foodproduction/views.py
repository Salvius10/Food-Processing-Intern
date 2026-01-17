from django.shortcuts import render, redirect
from .models import Productionmodel
from django.contrib import messages
from foodadmin.models import Adminpro
from django.http import HttpResponse
from foodtech.models import Encdata
import mimetypes
import os


# Create your views here.
def production(request):
    return render(request, 'production/production.html')


def register(request):
    if request.method == 'POST':
        username = request.POST["user-name"]
        email = request.POST["email"]
        password = request.POST["password1"]
        repeatpassword = request.POST["password2"]
        phone = request.POST["mobile"]
        if password == repeatpassword:
            pr = Productionmodel(name=username,mail=email,password=password,phone=phone).save()
            messages.info(request, 'Successfully Registered')
            return redirect('/login-production/')
        else:
            messages.error(request, 'Passwords should be same!!!')
    return render(request, 'production/rl/index.html')


def login(request):
    if request.method == 'POST':
        email = request.POST["email"]
        password = request.POST["password1"]
        # print(email)
        # print(password)
        try:
            pr = Adminpro.objects.get(mail=email, password=password)
            request.session['production'] = pr.mail
            messages.success(request, "Login Success")
            return redirect('/production/')
        except:
            messages.error(request, "Given details not found")
            return redirect('/login-production/')
    return render(request, 'production/rl/index.html')


def logout_production(request):
    if 'production' in request.session:
        request.session.pop('tech', None)
        # messages.success(request, 'Logged Out')
        return redirect('/')
    else:
        return redirect('/production/')


# def file_upload(request):
#     value = Encdata.objects.get()
#     if request.method == 'POST':
#         value.file = request.FILES['filename']
#         value.save()
#         return redirect('/production/')
#
#
def pro1(request):
    show = Encdata.objects.all().last()
    print(show.key)
    print(show.email)
    print("hello world")
    # value = Encdata.objects.all().latest('file')
    return render(request, 'production/production1.html', {'show': show})

from Crypto.Cipher import AES
import Crypto.Random
import random
import string
class Encryption_algorithm_:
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
        return dec
    def get_key(self):
        return self.key.decode()


def enc(request):
    # show = Encdata.objects.filter(approve=False)
    show = Encdata.objects.all().last()
    filename = 'new.txt.enc'
    a=Encryption_algorithm_(key=str(show.key).encode())
    filedata=a.decrypt_file(filename)
    response = HttpResponse(filedata, content_type="application/vnd.ms-excel")
    print(response)
    response['Content-Disposition'] = 'inline; filename=' + filename[:-4]
    return response

#
# def download_file(request):
#     # Define Django project base directory
#     BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#     # Define text file name
#     filename = 'new.txt.enc'
#     # Define the full file path
#     filepath = BASE_DIR + '\\' + filename
#     # Open the file for reading content
#     path = open(filepath, 'r')
#     # Set the mime type
#     mime_type, _ = mimetypes.guess_type(filepath)
#     # Set the return value of the HttpResponse
#     response = HttpResponse(path, content_type=mime_type)
#     # Set the HTTP header for sending to browser
#     response['Content-Disposition'] = "attachment; filename=%s" % filename
#     # Return the response value
#     return response
