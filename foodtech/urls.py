from django.urls import path
from . import views

urlpatterns = [
    path('tech/', views.tech),
    path('register-tech/', views.register),
    path('login-tech/', views.login),
    path('logout-tech/', views.logout_tech),
    path('data_set/', views.data_set),
    path('make_file/', views.make_file),
    path('enc_data/', views.enc_data),
    path('send_data/', views.send_data),
    path('show/', views.show),
    path('encfile/', views.encfile),
    path('sendfile/', views.sendfile)
    # path('file_upload/', views.file_upload)
]
