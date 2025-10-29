from django.db import models
from django.conf import settings
from django_tenants.models import TenantMixin, DomainMixin


class Role(models.TextChoices):
    ALUNO = 'ALUNO', 'Aluno'
    PROFESSOR = 'PROFESSOR', 'Professor'


class Customer(TenantMixin):
    name = models.CharField(
        max_length=100,
        unique=True
    )
    schema_name = models.CharField(
        max_length=63,
        unique=True,
        db_index=True
    )
    lms_ativo = models.BooleanField(
        default=True, 
        verbose_name="Sistema de Cursos (LMS) Ativo"
    )
    erp_ativo = models.BooleanField(
        default=False, 
        verbose_name="ERP Educacional Ativo"
    )
    blog_ativo = models.BooleanField(
        default=True, 
        verbose_name="Blog/Marketing Ativo"
    )

    auto_create_schema = True
    auto_drop_schema = True
    
    def __str__(self):
        return self.name
    
    def get_modulos_ativos(self):
        return {
            'LMS_ATIVO': self.lms_ativo,
            'ERP_ATIVO': self.erp_ativo,
            'BLOG_ATIVO': self.blog_ativo,
        }
    

class Perfil(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        primary_key=True
    )
    customer = models.ForeignKey(
        Customer, 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True
    )
    
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.ALUNO
    )

    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"
    

class Domain(DomainMixin):
    pass