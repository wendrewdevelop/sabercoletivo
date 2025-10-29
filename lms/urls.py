from django.urls import path
from .views import (
    CursoListView, 
    CursoDetailView, 
    AulaDetailView,
    InscricaoCreateView
)


app_name = 'lms'

urlpatterns = [
    path('', CursoListView.as_view(), name='lista_cursos'),
    path('<slug:slug>/', CursoDetailView.as_view(), name='detalhe_curso'),
    path('aula/<int:pk>/', AulaDetailView.as_view(), name='detalhe_aula'),
    path('<slug:slug>/inscrever/', InscricaoCreateView.as_view(), name='inscrever_curso'),
]