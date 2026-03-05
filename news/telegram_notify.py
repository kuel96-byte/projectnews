import requests
from django.conf import settings

def send_telegram_message(text):
    token = settings.TELEGRAM_BOT_TOKEN
    chat_id = settings.TELEGRAM_CHAT_ID
    url = f'https://api.telegram.org/bot{token}/sendMessage'

    data = {
        'chat_id': chat_id,
        'text': text
    }
    response = requests.post(url, data=data)
    if response.status_code == 200:
        print('✅ Сообщение отправлено!')
        return True
    else:
        print('❌ Ошибка отправки:', response.text)
        return False

def notify_about_new_article(article):
    message = f"""
    🔥 Новая статья на сайте!

    Автор: {article.author.username}
    Название: {article.title}

    Заходите почитать!
        """

    notify_about_new_article(article)