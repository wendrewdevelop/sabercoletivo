from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib import messages
from django.views.generic import TemplateView, FormView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from .models import Perfil, Role
from .forms import RegisterManualForm


User = get_user_model()

class IndexView(TemplateView):
    template_name = "index.html"

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs)
    

class HomeStudentView(TemplateView):
    template_name = "home-aluno.html"


class HomeCollaboratorView(TemplateView):
    template_name = "home-colaborador.html"
    

class InactiveModuleView(TemplateView):
    template_name = "inactive_module.html"


class CustomLoginView(LoginView):
    template_name = "login.html"

    def get_success_url(self):
        """
        Retorna a URL para a qual o usuário deve ser redirecionado após o login.
        """
        user = self.request.user

        try:
            perfil = Perfil.objects.get(user=user)
        except Perfil.DoesNotExist:
            return reverse_lazy('core:index')
        
        if perfil.role in [Role.PROFESSOR]:
            return reverse_lazy('core:home_collaborator')
        elif perfil.role == Role.ALUNO:
            return reverse_lazy('core:home_student')


class CustomLogoutView(LogoutView):
    next_page = '/login/'


class RegisterView(FormView):
    """
    Lida com o registro de Aluno ou Colaborador usando inputs HTML brutos.
    """
    template_name = 'register.html'
    form_class = RegisterManualForm
    success_url = reverse_lazy('core:login')

    def get_context_data(self, **kwargs):
        # Passa os dados do POST para manter os campos preenchidos em caso de erro
        context = super().get_context_data(**kwargs)
        if self.request.method == 'POST':
            context['form_data'] = self.request.POST
        return context

    def form_valid(self, form):
        # Obtém os dados validados do Formulário
        data = form.cleaned_data
        
        # 1. Cria o Usuário base
        try:
            user = User.objects.create(
                username=data['username'],
                email=data['email'],
                # Hashing da senha é crucial
                password=make_password(data['password']) 
            )
            # user.save() # create() já salva
            
        except Exception as e:
            # Captura erros como nome de usuário ou email já existentes
            messages.error(self.request, f"Erro ao criar usuário. Tente outro nome ou e-mail. Detalhe: {e}")
            return self.form_invalid(form)

        # 2. Cria o Objeto Perfil
        perfil = Perfil(user=user, role=data['role'])

        # 3. Associa ao Tenant Atual (Multi-Tenant)
        if self.request.tenant.schema_name != 'public':
            perfil.customer = self.request.tenant
            
        perfil.save()
        
        messages.success(self.request, "Cadastro realizado com sucesso! Faça login.")
        return super().form_valid(form)

    def form_invalid(self, form):
        # Adiciona mensagens de erro detalhadas (necessário, pois não renderizamos form.errors)
        for field, errors in form.errors.items():
            for error in errors:
                messages.error(self.request, f"Erro no campo '{field}': {error}")
        return redirect(self.request.path)


class AccessDeniedView(TemplateView):
    template_name = "access-denied.html"