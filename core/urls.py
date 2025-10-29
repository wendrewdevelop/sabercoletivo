from django.urls import path
from .views import (
    IndexView,
    HomeCollaboratorView,
    HomeStudentView,
    InactiveModuleView,
    CustomLoginView,
    CustomLogoutView,
    RegisterView
)

app_name = "core"

urlpatterns = [
    path(
        '',
        IndexView.as_view(),
        name='index'
    ),
    path(
        'home/collaborator/',
        HomeCollaboratorView.as_view(),
        name='home_collaborator'
    ),
    path(
        'home/student/',
        HomeStudentView.as_view(),
        name='home_student'
    ),
    path(
        'access-denied/',
        InactiveModuleView.as_view(),
        name='access_denied'
    ),
    path(
        'login/',
        CustomLoginView.as_view(),
        name='login'
    ),
    path(
        'logout/',
        CustomLogoutView.as_view(),
        name='logout'
    ),
    path(
        'register/',
        RegisterView.as_view(),
        name='register'
    )
]