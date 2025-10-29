from django import forms
from .models import Role # Importe seus Choices


REGISTRO_CHOICES = (
    (Role.ALUNO, 'Aluno'),
    (Role.PROFESSOR, 'Colaborador/Professor'),
)

class RegisterManualForm(forms.Form):
    username = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=True, min_length=8)
    role = forms.ChoiceField(choices=REGISTRO_CHOICES, required=True)


class LoginForm(forms.Form):
    """
    Formulário simples para validação de dados de login.
    Equivalente ao AuthenticationForm, mas sem a renderização complexa.
    """
    username = forms.CharField(max_length=254, required=True, label="Usuário ou E-mail")
    password = forms.CharField(widget=forms.PasswordInput, required=True, label="Senha")
    # O campo 'remember_me' será ignorado por enquanto na View, mas podemos recebê-lo
    # remember_me = forms.BooleanField(required=False)