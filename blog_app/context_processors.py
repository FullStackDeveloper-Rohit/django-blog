from .models import Category, SocialLink

def get_all_category(request):
    categories = Category.objects.all()
    return dict(categories=categories)

def get_all_social_link(request):
    social_link = SocialLink.objects.all()
    return dict(social_link=social_link)