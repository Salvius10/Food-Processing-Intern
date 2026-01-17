from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings
from .models import Vendormodel
from .models import Newdatamodel
from .models import Datamodel
from .models import Sendtopur
from foodadmin.models import Adminven
# from .models import Showvendor
import pandas as pd
import csv





def send_purchase(request, id):
    print("Hello Word")
    show = Adminven.objects.get(id=id)
    show.send = True
    show.save()
    print(id)
    return redirect('/vendorproduct/')




def register(request):
    if request.method == 'POST':
        vendorname = request.POST["vendor-name"]
        email = request.POST["email"]
        password = request.POST.get("password1")
        repeatpassword = request.POST["password2"]
        filename = request.FILES["filename"]
        account = request.POST['account']
        about = request.POST['about']
        # itemname = request.POST.get("item-name")
        # itemquantity = request.POST["item-quantity"]
        if password == repeatpassword:
            Vendormodel(vendorname=vendorname, email=email, password=password, filename=filename, account=account, about=about).save()
            messages.info(request, 'Successfully Registered')
            return redirect('/login/')
        else:
            messages.error(request, 'Passwords should be same!!!')
            return redirect('/login/')
    # ven = Vendormodel.objects.all()
    return render(request, 'vendor/rl/index.html')


def login(request):
    if request.method == 'POST':
        email = request.POST["email"]
        password = request.POST["password1"]

        try:
            ven = Adminven.objects.get(email=email, password=password)
            request.session['vendor'] = ven.email
            messages.success(request, "Login Success")
            return redirect('/vendorhome/')
        except:
            messages.error(request, "Given details not found")
            return redirect('/login/')
    return render(request, 'vendor/rl/index.html')


def vendorhome(request):
    return render(request, 'vendor/vend.html')


def vendorproduct(request):
    if 'vendor' in request.session:
        show = Adminven.objects.filter(email=request.session['vendor'], send=False)
        return render(request, 'vendor/vendorproduct.html', {'show': show})


def upload_data(request):
    # st = Adminven.objects.filter(id=id)
    # filename = f'media/{settings.MEDIA_ROOT}/{st.filename}'
    filename = 'media/dataset.csv'
    with open(filename, 'r') as data:
        for line in csv.DictReader(data):
            new = Datamodel()
            new.product = line['product']
            new.category = line['category']
            new.fat_100g = line['fat_100g']
            new.carbohydrates_100g = line['carbohydrates_100g']
            new.sugars_100g = line['sugars_100g']
            new.proteins_100g = line['proteins_100g']
            new.salt_100g = line['salt_100g']
            new.energy_100g = line['energy_100g']
            new.email=request.session['vendor']
            new.save()
        return redirect('/vendorhome/')


def logout(request):
    if 'vendor' in request.session:
        request.session.pop('vendor', None)
        # messages.success(request, 'Logged out')
        return redirect('/')
    else:
        return redirect('/vendor/')


# def sendtopur(request):
#     if 'vendor' in request.session:
#         new1 = Datamodel.objects.filter(send=False)
#         return render(request, 'vendor/vendor1.html', {'new1': new1})


# def sendtable(request):
#     if 'vendor' in request.session:
#         new1 = Datamodel.objects.filter(send=False)
#         # new.send = True
#         for i in new1:
#             i.send = True
#             i.save()
#         return redirect('/sendtopur/')




def vendor_show(request):
    if 'vendor' in request.session:
        new1 = Datamodel.objects.filter(send=False)
        return render(request, 'vendor/vendorshow.html', {'new1': new1})


def show_table(request):
    if 'vendor' in request.session:
        new1 = Datamodel.objects.filter(send=False)
        for i in new1:
            i.send = True
            i.save()
        messages.success(request, "Successfully Sent to Purchase Team")
        return redirect('/vendor_show/')


# def show_table(request):
#     if 'vendor' in request.session:
    #     new1 = Datamodel.objects.filter(email=request.session['vendor'])
    #     for i in new1:
    #         new2 = Newdatamodel()
    #         new2.product = i.product
    #         new2.category = i.category
    #         new2.fat_100g = i.fat_100g
    #         new2.carbohydrates_100g = i.carbohydrates_100g
    #         new2.sugars_100g = i.sugars_100g
    #         new2.proteins_100g = i.proteins_100g
    #         new2.salt_100g = i.salt_100g
    #         new2.energy_100g = i.energy_100g
    #         new2.save()
    #         print(i.product)
    #     new1.delete()
    # return redirect('/upload_data/')


# def csvtodict(request):
#     filename = 'dataset.csv'
#     with open(filename, 'r') as data:
#         for line in csv.DictReader(data):
#             print(line)
#     return render(request, 'vendor/vendor.html')


# def new(request):
#     value = pd.read_csv('dataset.csv')
#     for i in value:
#         print(i['product'])
#     return render(request, 'new.html')


# def new(request):
    # filename = 'dataset.csv'
    # with open(filename, 'r') as data:
    #     for line in csv.DictReader(data):
    #         new = Datamodel()
    #         new.product = line['product']
    #         new.category = line['category']
    #         new.fat_100g = line['fat_100g']
    #         new.carbohydrates_100g = line['carbohydrates_100g']
    #         new.sugars_100g = line['sugars_100g']
    #         new.proteins_100g = line['proteins_100g']
    #         new.salt_100g = line['salt_100g']
    #         new.energy_100g = line['energy_100g']
    #         # print(new.energy_100g)
    #         new.save()
    #         new1 = Datamodel.objects.all()
    #         # new.name = request.session['user']
    # return render(request, 'vendor/vendor.html')
