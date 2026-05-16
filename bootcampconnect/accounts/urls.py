from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("perfil/<str:username>/", views.profile, name="profile"),
    path("perfil/<str:username>/seguidores/", views.followers_list, name="followers"),
    path("perfil/<str:username>/seguidos/", views.following_list, name="following"),
    path("perfil/<str:username>/seguir/", views.follow, name="follow"),
    path("editar-perfil/", views.edit_profile, name="edit_profile"),
]
