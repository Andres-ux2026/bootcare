from django.urls import path
from . import views

urlpatterns = [
    path("", views.confessions_list, name="confessions"),
    path("crear/", views.create_confession, name="create_confession"),
    path("like/<int:confession_id>/", views.like_confession, name="like_confession"),
    path("comentar/<int:confession_id>/", views.add_comment, name="confession_comment"),
]
