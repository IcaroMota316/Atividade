# reserva/forms.py

from django import forms
from .models import Reserva
from django import forms
from django.contrib.auth.models import User
from .models import Perfil

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['quarto', 'data_checkin', 'data_checkout']
        widgets = {
            'data_checkin': forms.DateInput(attrs={'type': 'date'}),
            'data_checkout': forms.DateInput(attrs={'type': 'date'}),
        }

        
class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']

class PerfilForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ['foto', 'telefone']
