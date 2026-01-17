from django.urls import path
from . import views

urlpatterns = [
    path('home-admin/', views.index),
    path('login-admin/', views.login),
    path('logout-admin/', views.logout),
    path('vendor_view/', views.vendor_view),
    path('purchase_view/', views.purchase_view),
    path('tech_view/', views.tech_view),
    path('production_view/', views.production_view),
    # path('approve_users/', views.approve_users),
    path('approve_vendor/<int:id>/', views.approve_vendor),
    path('approve_purchase/<int:id>/', views.approve_purchase),
    path('approve_tech/<int:id>/', views.approve_tech),
    path('approve_pro/<int:id>/', views.approve_pro),
]
