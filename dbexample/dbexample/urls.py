"""
URL configuration for dbexample project.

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
from django.urls import path
from ninja import NinjaAPI
from api.views import router as api_router

api = NinjaAPI(
    title="DB Example",
    description="A simple django-ninja app, which uses PostgresSQL",
    version="1.0.0",
    docs_url="/docs/",
)
api.add_router("/", api_router)
urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
]
