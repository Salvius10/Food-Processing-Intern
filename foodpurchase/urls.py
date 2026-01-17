from django.urls import path
from . import views

urlpatterns = [
    path('purchase/', views.purchase),
    path('login-purchase/', views.login),
    path('logout-purchase/', views.logout_purchase),
    path('register-purchase/', views.register),
    path('update_item/<int:id>/', views.update_item),
    path('delete_item/<int:id>/', views.delete_item),
    path('approve_item/<int:id>/', views.approve_item),
    path('view_from_vendor/', views.viewvendor),
    path('allowvendor/', views.allowvendor),
    path('send_vendor/<int:id>/', views.send_vendor),
    path('viewdataset/', views.view_dataset),
    path('send_tech/', views.send_tech),
    path('send_pricing_request/', views.send_pricing_request),
]
