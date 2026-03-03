from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path("<int:id>/" , views.post, name = "post"),
    path("NewPost/", views.newPost, name = "newPost"),
    path("EditPost/<int:id>/" , views.editPost, name = "editPost"),
    path("DeletePost/<int:id>/", views.deletePost, name= 'deletePost')
]

