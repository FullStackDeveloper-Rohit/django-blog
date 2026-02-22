from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, redirect
from blog_app.models import Category, Blog, About, Comment
from django.db.models import Q
from .forms import RegisterForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login as loginUser, logout as logoutUser

# Create your views here.
def home(request):
    featured_posts = Blog.objects.filter(is_featured=True, status="Published").order_by("updated_at")
    posts = Blog.objects.filter(is_featured=False, status="Published").order_by("updated_at")
    try:
        about = About.objects.get()
    except:
        about = None
    context = {
        "featured_posts": featured_posts,
        "posts": posts,
        "about": about
    }
    return render(request, "home.html", context)

def post_by_category(request, category_id):
    posts = Blog.objects.filter(status="Published", category=category_id)
    category = get_object_or_404(Category, pk=category_id)
    context = {
        "posts": posts,
        "category": category
    }
    return render(request, "category.html", context)

def single_blog_post(request, slug):
    single_post = get_object_or_404(Blog, status="Published", slug=slug)
    if request.method == "POST":
        comments = Comment()
        comments.user = request.user
        comments.blog = single_post
        comments.comment = request.POST["comment"]
        comments.save()
        return HttpResponseRedirect(request.path_info)
    
    comments  = Comment.objects.filter(blog=single_post)
    comments_count = comments.count()
    context = {
        "single_post": single_post,
        "comments": comments,
        "comments_count": comments_count,
    }
    return render(request, "single_blog_post.html", context)

def search_post(request):
    keyword = request.GET.get("keyword")
    posts = Blog.objects.filter(Q(title__icontains=keyword)| Q(short_description__icontains=keyword) | Q(blog_body__icontains=keyword), status="Published")
    context = {
        "posts": posts,
        "keyword": keyword
    }
    return render(request, "search_post.html", context)

def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        forms = RegisterForm(request.POST)
        if forms.is_valid():
            forms.save()
            return redirect("login")
    else:
        forms = RegisterForm()
    context = {
        "forms": forms
    }
    return render(request, "register.html", context)

def login(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        forms = AuthenticationForm(request, request.POST)
        if forms.is_valid():
            username = forms.cleaned_data["username"]
            password = forms.cleaned_data["password"]
            user = authenticate(username=username, password=password)
            if user is not None:
                loginUser(request, user)
                return redirect("dashboard")
    else:
        forms = AuthenticationForm()
    context = {
        "forms": forms
    }
    return render(request, "login.html", context)

def logout(request):
    logoutUser(request)
    return redirect("home")