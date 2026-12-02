from django import views
from django.contrib import admin
from django.urls import path, include
from comunidadGamer import views

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='comunidad_list', permanent=False)),
    path('admin/', admin.site.urls),
    path('comunidades/', include('comunidadGamer.urls')),
    path("",views.index, name="index"),

]
