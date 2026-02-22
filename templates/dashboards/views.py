from django.shortcuts import render, redirect, get_object_or_404
from blog_app.models import Blog, Category
from django.contrib.auth.decorators import login_required
from dashboards.forms import CategoryForm

# Create your views here.
@login_required(login_url="login")
def dashboard(request):
    blog_count = Blog.objects.all().count()
    category_count = Category.objects.all().count()
    context = {
        "blog_count": blog_count,
        "category_count": category_count,
    }
    return render(request, "dashboards/dashboard.html", context)

def category(request):
    category = Category.objects.all()
    context = {
        "category": category
    }
    return render(request, "dashboards/category.html", context)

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

def deletCategory(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect("category")

def blog(request):
    blog = Blog.objects.all()
    context = {
        "blog": blog
    }
    return render(request, "dashboards/blog.html", context)