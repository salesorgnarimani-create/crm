from django.contrib import admin
from django.urls import path
from crm_core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),
]
