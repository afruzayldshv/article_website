import uuid
from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse

class Category(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, verbose_name='АЙДИ')
    name = models.CharField(max_length=60, verbose_name='Название')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class QuestionAnswer(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, verbose_name='АЙДИ')
    question = models.CharField(max_length=100, verbose_name='Вопрос')
    answer = models.TextField(verbose_name='Ответ')

    def __str__(self):
        return self.question

    class Meta:
        verbose_name = 'Вопрос/Ответ'
        verbose_name_plural = 'Вопросы/Ответы'


class Article(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, verbose_name='АЙДИ')
    title = models.CharField(max_length=100, verbose_name='Название')
    short_description = models.TextField(verbose_name='Краткое описание')
    full_description = models.TextField(blank=True, null=True, verbose_name='Полное описание')
    views = models.IntegerField(default=0, verbose_name='Количество просмотров')
    is_active = models.BooleanField(default=True, verbose_name='Активна ли статья?')
    image = models.ImageField(upload_to='articles/previews/', null=True, blank=True, verbose_name='Заставка')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата и время создание')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата и время обновления')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория')
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Автор')

    def get_absolute_url(self):
        return reverse('article_page',kwargs={'article_id':self.id})

    def get_detailed_info(self):
        return {
            'total views': self.views,
            'category': self.category.name,
            'author': self.author.username,
            'total comments': self.comment_set.all().count(),
            'total likes': self.likes.user.all().count(),
            'total dislikes': self.dislikes.user.all().count(),
            'created at': self.created_at
        }

    def __str__(self):
        return self.title

    def get_image(self):
        if self.image:
            return self.image.url
        return 'https://www.electro-master.ru/upload/iblock/229/rvm0lq8czgvqmty04rjrgkqxkm0pk5bp.jpg'

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'


class Comment(models.Model):
    text = models.TextField(verbose_name='Текст')
    article = models.ForeignKey(Article, on_delete=models.CASCADE, verbose_name='Статья', null=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата и время создание')
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Автор')

    def __str__(self):
        return f'{self.text}'[:100] + '...'

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'


def make_article_path(instance, filename):
    return f'articles/gallery/{instance.article.id}/{filename}'


class ArticleImage(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='images', verbose_name='Статья')
    image = models.ImageField(upload_to=make_article_path, verbose_name='Фото')

class Like(models.Model):
    article=models.OneToOneField(Article,on_delete=models.CASCADE,related_name='likes')
    user=models.ManyToManyField(User,related_name='likes')

class Dislike(models.Model):
    article=models.OneToOneField(Article,on_delete=models.CASCADE,related_name='dislikes')
    user=models.ManyToManyField(User,related_name='dislikes')

class ArticleViewsCount(models.Model):
    article=models.ForeignKey(Article,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
