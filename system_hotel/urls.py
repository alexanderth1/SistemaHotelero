"""
URL configuration for system_hotel project.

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
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from Hotel import views as hotel_views
from Hotel.forms import CustomLoginForm

urlpatterns = [
    path('admin/', admin.site.urls),

    # --- AUTENTICACIÓN (Login / Logout / Registro) ---
    path('', auth_views.LoginView.as_view(
        template_name='auth/login.html',
        authentication_form=CustomLoginForm
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('registro/', hotel_views.signup_view, name='signup'),

    # --- INCLUIR RUTAS DE LA APP 'Hotel' ---
    # Esto delega el resto de URLs al archivo Hotel/urls.py
    path('', include('Hotel.urls')),
]
