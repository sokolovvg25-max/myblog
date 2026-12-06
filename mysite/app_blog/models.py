# -*- coding: utf-8 -*-
from django.utils import timezone
from django.db import models
from django.urls import reverse


class Category(models.Model):
    category = models.CharField(verbose_name=u'Категорія',
                                max_length=250,
                                help_text=u'Максимум 250 символів')
    slug = models.SlugField(u'Слаг')
    objects = models.Manager()

    class Meta:
        verbose_name = u'Категорія для публікації'
        verbose_name_plural = u'Категорії для публікацій'

    def __str__(self):
        return self.category

    def get_absolute_url(self):
        try:
            url = reverse('articles-category-list',
                          kwargs={'slug': self.slug})
        except:
            url = "/"
        return url


class Article(models.Model):
    title = models.CharField(verbose_name=u'Заголовок',
                             max_length=250,
                             help_text=u'Максимум 250 сим.')
    description = models.TextField(blank=True, verbose_name=u'Опис')
    pub_date = models.DateTimeField(verbose_name=u'Дата публікації',
                                    default=timezone.now)
    slug = models.SlugField(verbose_name=u'Слаг',
                            unique_for_date='pub_date')
    main_page = models.BooleanField(verbose_name=u'Головна',
                                    default=False,
                                    help_text=u'Показувати')
    category = models.ForeignKey(Category,
                                 related_name='news',
                                 blank=True,
                                 null=True,
                                 verbose_name=u'Категорія',
                                 on_delete=models.CASCADE)
    objects = models.Manager()

    views = models.PositiveIntegerField('Перегляди', default=0)
    likes = models.PositiveIntegerField('Вподобання', default=0)

    class Meta:
        ordering = ['-pub_date']
        verbose_name = u'Публікація'
        verbose_name_plural = u'Публікації'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        try:
            url = reverse('news-detail',
                          kwargs={
                              'year': self.pub_date.strftime("%Y"),
                              'month': self.pub_date.strftime("%m"),
                              'day': self.pub_date.strftime("%d"),
                              'slug': self.slug,
                          })
        except:
            url = "/"
        return url


class ArticleImage(models.Model):
    article = models.ForeignKey(Article,
                                verbose_name=u'Стаття',
                                related_name='images',
                                on_delete=models.CASCADE)
    image = models.ImageField(verbose_name=u'Фото', upload_to='photos')
    title = models.CharField(verbose_name=u'Заголовок',
                             max_length=250,
                             help_text=u'Максимум 250 сим.',
                             blank=True)

    class Meta:
        verbose_name = u'Фото для статті'
        verbose_name_plural = u'Фото для статті'

    def __str__(self):
        return self.title

    @property
    def filename(self):
        return self.image.name.rsplit('/', 1)[-1]

class Comment(models.Model):
    article = models.ForeignKey(
        Article,
        verbose_name='Публікація',
        related_name='comments',
        on_delete=models.CASCADE
    )
    author_name = models.CharField('Ім’я автора', max_length=100)
    text = models.TextField('Текст коментаря')
    created_at = models.DateTimeField('Дата створення', auto_now_add=True)
    is_active = models.BooleanField('Активний', default=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Коментар'
        verbose_name_plural = 'Коментарі'

    def __str__(self):
        return f'{self.author_name}: {self.text[:30]}'
