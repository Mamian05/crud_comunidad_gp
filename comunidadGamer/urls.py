from django.urls import path
from django.contrib.auth import views as auth_views
from comunidadGamer import views

urlpatterns = [
    path('', views.comunidad_list, name='comunidad_list'),
    path('new/', views.crear_comunidad, name='crear_comunidad'),
    path('editar/<int:pk>/', views.editar_comunidad, name='editar_comunidad'),
    path('delete/<int:pk>/', views.eliminar_comunidad, name='eliminar_comunidad'),
    path('generar_pdf/', views.generar_pdf_comunidades, name='generar_pdf_comunidades'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
]
