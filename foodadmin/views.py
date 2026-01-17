from django.shortcuts import render, redirect
from django.contrib import messages
from foodvendor.models import Vendormodel
from foodpurchase.models import Purchasemodel
from foodtech.models import Techmodel
from foodproduction.models import Productionmodel
from .models import Adminven
from .models import Adminpur
from .models import Admintech
from .models import Adminpro


# Create your views here.
def index(request):
    return render(request, 'adm/admin.html')


def login(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password1']
        if email == "admin@gmail.com" and password == "admin":
            request.session['admin'] = 'admin@gmail.com'
            messages.success(request, "Login Success")
            return redirect('/home-admin/')
        elif email != "admin@gmail.com":
            messages.error(request, "Wrong Admin Email")
            return redirect('/login-admin/')
        elif password != "admin":
            messages.error(request, "Wrong Admin Password")
            return redirect('/login-admin')
    return render(request, 'adm/l/index.html')


def logout(request):
    if 'admin' in request.session:
        request.session.pop('admin', None)
        # messages.success(request, 'logged out')
        return redirect('/')
    else:
        return redirect('adm/admin.html')


def approve_vendor(request, id):
    if 'admin' in request.session:
        ven_datas = Vendormodel.objects.get(pk=id)
        # print(ven_datas.vendorname)
        Adminven(vendorname=ven_datas.vendorname, email=ven_datas.email, password=ven_datas.password, filename=ven_datas.filename).save()
        ven_datas.delete()
        return redirect('/vendor_view/')
    else:
        messages.error(request, "First Login To the Admin Page...")
        return redirect('/home-admin/')


def approve_purchase(request, id):
    if 'admin' in request.session:
        pur_datas = Purchasemodel.objects.get(pk=id)
        # print(pur_datas.name)
        Adminpur(name=pur_datas.name,mail=pur_datas.mail,password=pur_datas.password,
                 phone=pur_datas.phone).save()
        pur_datas.delete()
        return redirect('/purchase_view/')
    else:
        messages.error(request, "First Login To the Admin Page...")
        return redirect('/home-admin/')


def approve_tech(request, id):
    if 'admin' in request.session:
        tech_datas = Techmodel.objects.get(pk=id)
        print(tech_datas.name)
        Admintech(name=tech_datas.name, mail=tech_datas.mail, password=tech_datas.password,
                 phone=tech_datas.phone).save()
        tech_datas.delete()
        return redirect('/tech_view/')
    else:
        messages.error(request, "First Login To the Admin Page...")
        return redirect('/home-admin/')


def approve_pro(request, id):
    if 'admin' in request.session:
        pro_datas = Productionmodel.objects.get(pk=id)
        print(pro_datas.name)
        Adminpro(name=pro_datas.name, mail=pro_datas.mail, password=pro_datas.password,
                 phone=pro_datas.phone).save()
        pro_datas.delete()
        return redirect('/production_view/')
    else:
        messages.error(request, "First Login To the Admin Page...")
        return redirect('/home-admin/')


# def approve_users(request):
#     ven_datas = Vendormodel.objects.all()
#     pur_datas = Purchasemodel.objects.all()
#     return render(request, 'adm/admin.html', {'ven_datas': ven_datas, 'pur_datas': pur_datas})


def vendor_view(request):
    if 'admin' in request.session:
        ven_datas = Vendormodel.objects.all()
        return render(request, 'adm/adminvendor.html', {'ven_datas': ven_datas})
    else:
        messages.error(request, "First Login To the Admin Page...")
        return redirect('/home-admin/')


def purchase_view(request):
    if 'admin' in request.session:
        pur_datas = Purchasemodel.objects.all()
        return render(request, 'adm/adminpurchase.html', {'pur_datas': pur_datas})
    else:
        messages.error(request, "First Login To the Admin Page...")
        return redirect('/home-admin/')


def tech_view(request):
    if 'admin' in request.session:
        tech_datas = Techmodel.objects.all()
        return render(request, 'adm/admintech.html', {'tech_datas': tech_datas})
    else:
        messages.error(request, "First Login To the Admin Page...")
        return redirect('/home-admin/')


def production_view(request):
    if 'admin' in request.session:
        pro_datas = Productionmodel.objects.all()
        return render(request, 'adm/adminproduction.html', {'pro_datas': pro_datas})
    else:
        messages.error(request, "First Login To the Admin Page...")
        return redirect('/home-admin/')

# def approve_purchase(request):
#     return render(request, 'adm/admin.html')

