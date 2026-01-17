from django.shortcuts import render, redirect
from .models import Techmodel
from django.contrib import messages
from foodadmin.models import Admintech
from foodvendor.models import Datamodel
import Crypto
from Crypto.Cipher import AES
import Crypto.Random
import random
import string
import os
from foodtech.models import Encdata
from django.contrib import messages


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


def tech(request):
    return render(request, 'tech/tech.html')


def register(request):
    if request.method == 'POST':
        username = request.POST["user-name"]
        email = request.POST["email"]
        password = request.POST["password1"]
        repeatpassword = request.POST["password2"]
        phone = request.POST["mobile"]
        if password == repeatpassword:
            Techmodel(name=username,mail=email,password=password,phone=phone).save()
            messages.info(request, 'Successfully Registered')
            return redirect('/login-tech/')
        else:
            messages.error(request, 'Passwords should be same!!!')
    return render(request, 'tech/rl/index.html')


def login(request):
    if request.method == 'POST':
        email = request.POST["email"]
        password = request.POST["password1"]
        # print(email)
        # print(password)
        try:
            te = Admintech.objects.get(mail=email, password=password)
            request.session['tech'] = te.mail
            messages.success(request, "Login Success")
            return redirect('/tech/')
        except:
            messages.error(request, "Given details not found")
            return redirect('/login-tech/')
    return render(request, 'tech/rl/index.html')


def logout_tech(request):
    if 'tech' in request.session:
        request.session.pop('tech', None)
        # messages.success(request, 'Logged out')
        return redirect('/')
    else:
        return redirect('/tech/')


def data_set(request):
    new = Datamodel.objects.filter(send=False, allow=True,makefile=False)
    return render(request, 'tech/tech1.html', {'new': new})

def make_file(request):
    new = Datamodel.objects.filter(send=False, allow=True,makefile=False)
    for i in new:
        i.makefile=True
        i.save()

    s = ""
    for i in new:
        products = i.product, i.category, i.fat_100g, i.carbohydrates_100g, i.sugars_100g, i.proteins_100g, i.salt_100g, i.energy_100g, i.email
        f = open("new.txt", "a")
        f.write(str(products))
        f.write('\n')
        f.close()

        s+=str(products)
    messages.info(request, "File Creation Success")
    return redirect('/data_set/')



def encfile(request):
    new = Datamodel.objects.filter(send=False, allow=True,encfile=False,makefile=True)
    return render(request, 'tech/techenc.html', {'new': new})


def enc_data(request):
    if 'tech' in request.session:
        new = Datamodel.objects.filter(send=False, allow=True, encfile=False)
        for i in new:
            i.encfile=True
            i.save()
        new1 = Encdata()
        # print('outside', new1.email)
        inside = request.session['tech']
        # print(request.session['tech'])
        print(new[0].email)
        # print(inside)
        data = Encryption_algorithm()
        data.encrypt_file('new.txt')
        # print(d)
        new1.key = data.get_key()
        new1.email = inside
        new1.save()
        with open("new.txt", 'r+') as f:
            f.truncate(0)
        messages.info(request, "Encryption Done")
        return redirect('/encfile/')


def sendfile(request):
    new = Datamodel.objects.filter(send=False, allow=True,encfile=True)
    return render(request, 'tech/techsend.html', {'new': new})


def send_data(request):
    # new = Datamodel.objects.filter(send=False, allow=True)
    # for i in new:
    #     i.send = True
    #     i.allow = False
    #     i.save()
    Datamodel.objects.all().delete()
    with open("new.txt", 'r+') as f:
        f.truncate(0)
    messages.info(request, "File Sent to Production")
    return redirect('/sendfile/')




def show(request):
    pass





# def file_upload(request):
#     value = Encdata.objects.filter(approve=False)
#     if request.method == 'POST':
#         for i in value:
#             i.file = request.FILES['filename']
#             i.save()
#         return redirect('/')
#     return render(request, 'index.html')


# def tech_data(request):
#     new = Datamodel.objects.filter(send=False, allow=True)
#     print(new)
#
#     new1 = Encdata()
#     for i in new:
#         print(i.email)
#         products = i.product, i.category, i.fat_100g, i.carbohydrates_100g, i.sugars_100g, i.proteins_100g, i.salt_100g, i.energy_100g, i.email
#         f = open("foodtech\\new.txt", "a")
#         f.write(str(products))
#         f.write('\n')
#         f.close()
#         # i.send = True
#         # i.allow = False
#         # i.save()
#     data = Encryption_algorithm()
#     r = data.encrypt_file('new.txt')
#     print(r)
#     key = data.get_key()
#     print(data.get_key())
#     # new1.email = new.email
#     # new1.file = file
#     new1.key = key
#     new1.save()
#     return redirect('/data_set/')
