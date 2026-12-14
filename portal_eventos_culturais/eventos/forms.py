from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Evento

class CadastroForm(UserCreationForm):
    email = forms.EmailField(required=True, label="E-mail")

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        labels = {"username": "Nome de usuário"}

class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = ["titulo", "descricao", "categoria", "imagem", "status"]
        widgets = {"descricao": forms.Textarea(attrs={"rows": 5})}
