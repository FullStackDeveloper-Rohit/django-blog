from django.shortcuts import render, redirect, get_object_or_404
from blog_app.models import Blog, Category
from django.contrib.auth.decorators import login_required
from .forms import CategoryForm, BlogForm, UserForm
from django.template.defaultfilters import slugify
from django.contrib.auth.models import User
from django.core.paginator import Paginator

# Create your views here.
@login_required(login_url="login")
def dashboard(request):
    blog_count = Blog.objects.all().count()
    category_count = Category.objects.all().count()
    user_count = User.objects.all().count()
    context = {
        "blog_count": blog_count,
        "category_count": category_count,
        "user_count": user_count,
    }
    return render(request, "dashboards/dashboard.html", context)

@login_required(login_url="login")
def category(request):
    category = Category.objects.all().order_by("-created_at")

    paginator = Paginator(category, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        "page_obj": page_obj
    }
    return render(request, "dashboards/category.html", context)

@login_required(login_url="login")
def addCategory(request):
    if request.method == "POST":
        forms = CategoryForm(request.POST)
        if forms.is_valid():
            forms.save()
            return redirect("category")
    
    forms = CategoryForm()
    context = {
        "forms": forms
    }
    return render(request, "dashboards/add_category.html", context)

@login_required(login_url="login")
def editCategory(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        forms = CategoryForm(request.POST, instance=category)
        if forms.is_valid():
            forms.save()
            return redirect("category")
    forms = CategoryForm(instance=category)
    context = {
        "forms": forms,
        "category": category
    }
    return render(request, "dashboards/edit_category.html", context)

@login_required(login_url="login")
def deletCategory(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect("category")

@login_required(login_url="login")
def blog(request):
    blogs = Blog.objects.all().order_by("-created_at")

    paginator = Paginator(blogs, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        "page_obj": page_obj
    }
    return render(request, "dashboards/blog.html", context)

@login_required(login_url="login")
def addBlog(request):
    if request.method == "POST":
        forms = BlogForm(request.POST, request.FILES)
        if forms.is_valid():
            blog = forms.save(commit=False)
            blog.author = request.user
            blog.save()
            title = forms.cleaned_data["title"]
            blog.slug = slugify(title)+'-'+str(blog.id)
            blog.save()
            return redirect("blog")
    forms = BlogForm()
    context = {
        "forms": forms
    }
    return render(request, "dashboards/add_blog.html", context)

@login_required(login_url="login")
def editBlog(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == "POST":
        forms = BlogForm(request.POST, request.FILES, instance=blog)
        if forms.is_valid():
            blog = forms.save()
            title = forms.cleaned_data["title"]
            blog.slug = slugify(title)+'-'+str(blog.id)
            blog.save()
            return redirect("blog")
    forms = BlogForm(instance=blog)
    context = {
        "forms": forms,
        "blog": blog
    }
    return render(request, "dashboards/edit_blog.html", context)

@login_required(login_url="login")
def deleteBlog(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    blog.delete()
    return redirect("blog")

@login_required(login_url="login")
def user(request):
    users = User.objects.all().order_by("-date_joined")
    
    paginator = Paginator(users, 10)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {
        "page_obj": page_obj
    }
    return render(request, "dashboards/user.html", context)

@login_required(login_url="login")
def addUser(request):
    if request.method == "POST":
        forms = UserForm(request.POST)
        if forms.is_valid():
            forms.save()
            return redirect("user")
        else:
            print(forms.errors)
    forms = UserForm()
    context = {
        "forms": forms
    }
    return render(request, "dashboards/add_user.html", context)

@login_required(login_url="login")
def editUser(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == "POST":
        forms = UserForm(request.POST, instance=user)
        if forms.is_valid():
            forms.save()
            return redirect("user")
    forms = UserForm(instance=user)
    context = {
        "forms": forms,
        "user": user
    }
    return render(request, "dashboards/edit_user.html", context)

@login_required(login_url="login")
def deleteUser(request, pk):
    user = get_object_or_404(User, pk=pk)
    user.delete()
    return redirect("user")