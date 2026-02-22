from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    # Category CRUD
    path("category/", views.category, name="category"),
    path("category/add/", views.addCategory, name="add_category"),
    path("category/edit/<int:pk>/", views.editCategory, name="edit_category"),
    path("category/delet/<int:pk>/", views.deletCategory, name="delet_category"),

    # Blog CRUD
    path("blog/", views.blog, name="blog"),
    path("blog/add/", views.addBlog, name="add_blog"),
    path("blog/edit/<int:pk>/", views.editBlog, name="edit_blog"),
    path("blog/delete/<int:pk>/", views.deleteBlog, name="delete_blog"),

    # User CRUD
    path("user/", views.user, name="user"),
    path("user/add/", views.addUser, name="add_user"),
    path("user/edit/<int:pk>/", views.editUser, name="edit_user"),
    path("user/delete/<int:pk>/", views.deleteUser, name="delete_user"),
]