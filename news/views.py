from django.shortcuts import render, get_object_or_404
from .models import NewsArticle

def news_list(request):
    news_articles = NewsArticle.objects.filter(is_published=True)
    context = {
        'news_articles': news_articles,
    }
    return render(request, 'news/list.html', context)

def news_detail(request, article_id):
    article = get_object_or_404(NewsArticle, id=article_id, is_published=True)
    context = {
        'article': article,
    }
    return render(request, 'news/detail.html', context)

