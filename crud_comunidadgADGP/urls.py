from django.contrib import admin
from django.urls import path, include
from comunidadGamer import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('comunidades/', include('comunidadGamer.urls')),
    path('', views.index, name='index'),
]
