from django.db import models
from apps.common.models import BaseTimedModel
from django.contrib.auth.models import User
from django.urls import reverse

# Create your models here.



class HomeSlider(BaseTimedModel):
    title = models.CharField(max_length=50, verbose_name='Заголовок')
    description = models.TextField(verbose_name='Описание')
    image = models.ImageField(upload_to='slider/', verbose_name='Фото')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Слайд'
        verbose_name_plural = 'Слайды'


class Category(BaseTimedModel):
    title = models.CharField(unique=True, max_length=70, verbose_name='Название')
    slug = models.SlugField(unique=True, verbose_name='Слаг')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Post(BaseTimedModel):
    title = models.CharField(unique=True, max_length=70, verbose_name='Название')
    slug = models.SlugField(unique=True, verbose_name='Слаг')
    short_description = models.TextField(verbose_name='Короткое описание')
    full_description = models.TextField(null=True, blank=True,verbose_name='Полное описание')
    views_quantity = models.IntegerField(default=0, verbose_name='Кол-во просмотров')
    preview = models.ImageField(upload_to='posts/previews/', null=True, blank=True, verbose_name='Превью')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='posts', verbose_name='Категория')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts', verbose_name='Автор')

    def get_absolute_url(self):
        return reverse('post_details', kwargs={'post_slug': self.slug})

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Пост'
        verbose_name_plural = 'Посты'


class Comment(BaseTimedModel):
    text = models.TextField()
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'


def get_image_path(instance, filename):
    return f'posts/photos/{instance.post.slug}/{filename}'


class PostPhoto(BaseTimedModel):
    image = models.ImageField(upload_to=get_image_path)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='images')

    class Meta:
        verbose_name = 'Фото поста'
        verbose_name_plural = 'Фото поста'


class PostViewsCount(BaseTimedModel):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    author = models.ForeignKey(User, on_delete=models.CASCADE)


class Like(BaseTimedModel):
    post = models.OneToOneField(Post, on_delete=models.CASCADE, related_name='likes')
    author = models.ManyToManyField(User, related_name='likes')


class Dislike(BaseTimedModel):
    post = models.OneToOneField(Post, on_delete=models.CASCADE, related_name='dislikes')
    author = models.ManyToManyField(User, related_name='dislikes')


class PostReport(BaseTimedModel):
    class ReportTypeChoices(models.TextChoices):
        TYPE_1 = ('type_1', 'Неприемлимый контент')
        TYPE_2 = ('type_2', 'Авторские права')
        TYPE_3 = ('type_3', 'Незаконно')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='reports', verbose_name='Пост')
    text = models.TextField(verbose_name='Описание')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reports', verbose_name='Пользователь')
    report_type = models.CharField(max_length=100, choices=ReportTypeChoices.choices, verbose_name='Типы жалоб')

    def __str__(self):
        return f'{self.post.title}: {self.get_report_type_display()}'

    class Meta:
        verbose_name = 'Жалоба'
        verbose_name_plural = 'Жалобы'

