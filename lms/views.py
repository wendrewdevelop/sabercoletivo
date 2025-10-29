from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from django.shortcuts import redirect
from core.decorators import modulo_necessario
from core.mixins import StudentRequiredMixin


LMS_KEY = 'LMS_ATIVO'

@method_decorator(modulo_necessario(LMS_KEY), name='dispatch')
class CursoListView(StudentRequiredMixin, ListView):
    """Lista todos os cursos disponíveis para o Tenant."""
    template_name = 'lms/lista_cursos.html'
    context_object_name = 'cursos'

    def get_queryset(self):
        pass

@method_decorator(modulo_necessario(LMS_KEY), name='dispatch')
class CursoDetailView(StudentRequiredMixin, DetailView):
    """Exibe o detalhe de um curso."""
    template_name = 'lms/detalhe_curso.html'

@method_decorator(modulo_necessario(LMS_KEY), name='dispatch')
class AulaDetailView(StudentRequiredMixin, DetailView):
    """Exibe o conteúdo da aula e registra o progresso."""
    template_name = 'lms/detalhe_aula.html'

@method_decorator(modulo_necessario(LMS_KEY), name='dispatch')
class InscricaoCreateView(StudentRequiredMixin, CreateView):
    """Permite ao usuário se inscrever em um curso."""
    fields = []
    template_name = 'lms/inscricao_form.html'