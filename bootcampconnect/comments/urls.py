from django.urls import path
from . import views

urlpatterns = [
    path("agregar/<int:post_id>/", views.add_comment, name="add_comment"),
    path("eliminar/<int:comment_id>/", views.delete_comment, name="delete_comment"),
]
