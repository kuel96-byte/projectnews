from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from news.forms import ArticleForm
from news.models import Article


@login_required
def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect('article_detail', article_id=article.id)
    else:
        # GET запрос - показываем пустую форму
        form = ArticleForm()

    return render(request, 'news/article_form.html', {'form': form})


def article_detail(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    return render(request, 'news/article_detail.html', {'article': article})

def article_list(request):
    # Получаем все статьи, сортируем по дате (сначала новые)
    articles = Article.objects.filter(is_published=True).order_by('-created_at')
    return render(request, 'news/article_list.html', {'articles': articles})