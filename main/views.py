from django.shortcuts import render
from projects.models import Project
from news.models import NewsArticle

def home(request):
    # عرض آخر 3 مشاريع نشطة
    featured_projects = Project.objects.filter(is_active=True)[:3]
    # عرض آخر 3 أخبار
    latest_news = NewsArticle.objects.filter(is_published=True)[:3]
    
    context = {
        'featured_projects': featured_projects,
        'latest_news': latest_news,
    }
    return render(request, 'main/home.html', context)

