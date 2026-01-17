from django.urls import path
from . import views

urlpatterns = [

    path('register/', views.register),
    path('login/', views.login),
    path('logout/', views.logout),
    path('vendorhome/', views.vendorhome),
    path('vendorproduct/', views.vendorproduct),
    path('send_purchase/<int:id>/', views.send_purchase),
    path('upload_data/', views.upload_data),
    path('vendor_show/', views.vendor_show),
    path('show_table/', views.show_table)
]
