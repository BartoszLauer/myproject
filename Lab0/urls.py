from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('lab1-i-lab2/', include('lab1_i_lab2.urls')),
    path('lab-4/', include('lab_4.urls')),
    path('lab-7/', include('lab_7.urls')),
    path('admin/', admin.site.urls),
]
