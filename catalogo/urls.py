from django.contrib import admin
from django.urls import path
from catalogo import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path ('', views.inicio_catalogo, name='catalogo'),
    path('producto/<int:pk>/', views.detalle_producto, name='detalle_producto'),
    path ('comprobante/<str:codigo>/', views.comprobante_encargo, name='comprobante_encargo'),

    path('registro/', views.registro, name='registro'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('mis-encargos/', views.mis_encargos, name='mis_encargos'),
]
