from django.contrib.auth.mixins import UserPassesTestMixin
from django.urls import reverse_lazy
from django.shortcuts import redirect
from .models import Role


class StudentRequiredMixin(UserPassesTestMixin):
    """Garante que apenas usuários com a role ALUNO tenham acesso."""
    login_url = reverse_lazy('core:login') 

    def test_func(self):
        return self.request.user.is_authenticated and \
               getattr(self.request.user, 'perfil', None) and \
               self.request.user.perfil.role == Role.ALUNO
    
    def handle_no_permission(self):
        return redirect(reverse_lazy('core:acesso_nao_autorizado'))


class CollaboratorRequiredMixin(UserPassesTestMixin):
    """Garante que apenas usuários PROFESSOR ou ADMIN_ERP tenham acesso."""
    login_url = reverse_lazy('core:login')

    def test_func(self):
        return self.request.user.is_authenticated and \
               getattr(self.request.user, 'perfil', None) and \
               self.request.user.perfil.role in [Role.PROFESSOR]
    
    def handle_no_permission(self):
        return redirect(reverse_lazy('core:acesso_nao_autorizado'))