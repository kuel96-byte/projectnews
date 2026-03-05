from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from news.forms import ArticleForm
from news.models import Article
from django.contrib.auth.decorators import login_required
from .telegram_notify import notify_about_new_article
from .telegram_notify import send_telegram_message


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
    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'news/article_list.html', {'articles': articles})

@login_required
def my_articles(request):
    articles = Article.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'news/my_articles.html', {'articles': articles})


@login_required
def article_delete(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    if article.author != request.user:
        return redirect('article_list')

    if request.method == 'POST':
        article.delete()
        return redirect('my_articles')

    return render(request, 'news/article_confirm_delete.html', {'article': article})


@login_required
def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()

            # Формируем сообщение
            message = f"Новая статья от {article.author.username}: {article.title}"

            # Отправляем
            send_telegram_message(message)

            return redirect('article_detail', article_id=article.id)
    else:
        form = ArticleForm()

    return render(request, 'news/article_form.html', {'form': form})