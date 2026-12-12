from django import forms
from django.utils import timezone
from .models import Encargo
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class EncargoForm(forms.ModelForm):
    class Meta:
        model = Encargo
        fields = ['nombre_cliente', 'correo_cliente', 'fecha_retiro', 'cantidad_unidades']
        widgets = {
            'nombre_cliente': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tu nombre completo'}),
            'correo_cliente': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@ejemplo.cl'}),
            'fecha_retiro': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'cantidad_unidades': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 3}),
        }

    def clean_fecha_retiro(self):
        fecha = self.cleaned_data['fecha_retiro']
        if fecha < timezone.localdate():
            raise forms.ValidationError('La fecha de retiro no puede ser anterior a hoy.')
        return fecha

    def clean_cantidad_unidades(self):
        cantidad = self.cleaned_data['cantidad_unidades']
        if cantidad < 1 or cantidad > 3:
            raise forms.ValidationError('La cantidad debe estar entre 1 y 3.')
        return cantidad

class RegistroForm(UserCreationForm):
    first_name = forms.CharField(label='Nombre', max_length=150)
    email = forms.EmailField(label='Correo')

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'email')

    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Ya existe una cuenta con este correo.')
        return email