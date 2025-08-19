"""
URL configuration for codecompiler project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from compiler.views import (code_editor)
from Profile.views import main_views
#from Profile.views import (main_views)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("compiler.urls")),
    path("", main_views,name="raferlpage"),
    path("j", code_editor, name="editor"),
    path('<str:ref_code>/',main_views, name="main"),
    
]

