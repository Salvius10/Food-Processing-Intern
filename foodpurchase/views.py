from django.shortcuts import render, redirect
from .models import Purchasemodel
from .models import Purchaseapprove
from foodvendor.models import Sendtopur
from foodvendor.models import Datamodel
from foodvendor.models import Vendormodel
from foodadmin.models import Adminpur
from foodadmin.models import Adminven
from django.contrib import messages


# Create your views here.
# def purchase(request):
#     ven = Vendormodel.objects.all()
#     return render(request, 'purchase/purchase.html', {'ven': ven})
def purchase(request):
    return render(request, 'purchase/purchase.html')


def allowvendor(request):
    show = Adminven.objects.filter(send=True, approve=False)
    print(1)

    return render(request, 'purchase/purchase1.html', {'show': show})


def send_vendor(request, id):
    show = Adminven.objects.get(id=id)
    show.approve = True
    show.send = False
    show.save()
    return redirect('/allowvendor/')


def register(request):
    if request.method == 'POST':
        username = request.POST["user-name"]
        email = request.POST["email"]
        password = request.POST["password1"]
        repeatpassword = request.POST["password2"]
        phone = request.POST["mobile"]
        print(username)
        print(email)
        print(password)
        print(repeatpassword)
        print(phone)
        if password == repeatpassword:
            pur = Purchasemodel(name=username,mail=email,password=password,phone=phone).save()
            messages.info(request, 'Successfully Registered')
            return redirect('/login-purchase/')
        else:
            messages.error(request, 'Passwords should be same!!!')
            return redirect('/register-purchase/')
    return render(request, 'purchase/rl/index.html')


def login(request):
    if request.method == 'POST':
        email = request.POST["email"]
        password = request.POST["password1"]
        # print(email)
        # print(password)
        try:
            pu = Adminpur.objects.get(mail=email, password=password)
            request.session['purchase'] = pu.mail
            messages.success(request, "Login Success")
            return redirect('/purchase/')
        except:
            messages.error(request, "Given details not found")
            return redirect('/login-purchase/')
    return render(request, 'purchase/rl/index.html')


def delete_item(request, id):
    new1 = Datamodel.objects.get(pk=id)
    new1.delete()
    return redirect('/viewdataset/')


def update_item(request, id):
    if 'purchase' in request.session:
        upd = Vendormodel.objects.get(pk=id)
        if request.method == 'POST':
            upd.vendorname = request.POST["vendor-name"]
            upd.email = request.POST["email"]
            upd.password = request.POST["password1"]
            upd.itemname = request.POST["item-name"]
            upd.itemquantity = request.POST["item-quantity"]
            upd.save()
            return redirect('/purchase/')
        return render(request, 'update.html', {'upd': upd})


def approve_item(request, id):
    if 'purchase' in request.session:
        appr = Vendormodel.objects.get(pk=id)
        Purchaseapprove(vendorname=appr.vendorname, email=appr.email, password=appr.password,
                        itemname=appr.itemname, itemquantity=appr.itemquantity).save()
        appr.delete()
        return redirect('/purchase/')


def logout_purchase(request):
    if 'purchase' in request.session:
        request.session.pop('purchase', None)
        # messages.success(request, 'Logged out')
        return redirect('/')
    else:
        return redirect('/purchase/')


def viewvendor(request):
    new1 = Datamodel.objects.filter(send=True)
    return render(request, 'purchase/purchase.html', {'new1': new1})


def view_dataset(request):
    new1 = Datamodel.objects.filter(send=True)
    return render(request, 'purchase/purchase2.html', {'new1': new1})


def send_tech(request):
    new1 = Datamodel.objects.filter(send=True, allow=False)
    for i in new1:
        i.send = False
        i.allow = True
        i.save()
    return redirect('/viewdataset/')


def send_pricing_request(request):
    return render(request, 'purchase/purchase_payment.html')
