"""
URL configuration for hotel_business project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from hotel import views

urlpatterns = [
    path('', views.home),
    path('vhod/', views.login_view, name='login'),
    path('vyhod/', views.logout_view, name='logout'),
    path('manager/', views.manager_dashboard, name='manager_panel'),
    path('manager/clients/', views.client_list, name='client_list'),
]
