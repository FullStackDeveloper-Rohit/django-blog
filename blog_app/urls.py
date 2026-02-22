from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name="home"),
    path('category/<int:category_id>/', views.post_by_category, name="post_by_category"),
    path('blog/search/', views.search_post, name="search_post"),
    path('blog/<slug:slug>/', views.single_blog_post, name="single_blog_post"),
    path('register/', views.register, name="register"),
    path('login/', views.login, name="login"),
    path('logout/', views.logout, name="logout"),
]