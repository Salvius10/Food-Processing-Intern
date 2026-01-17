from django.urls import path
from . import views

urlpatterns = [
    path('production/', views.production),
    path('register-production/', views.register),
    path('login-production/', views.login),
    path('logout-production/', views.logout_production),
    # path('file_upload/', views.file_upload),
    path('pro1/', views.pro1),
    path('enc/', views.enc)
    # path('download/', views.download_file, name='download_file'),
]
