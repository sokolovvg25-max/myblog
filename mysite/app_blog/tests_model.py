# -*- coding: utf-8 -*-
from django.test import TestCase
from .models import Category, Article


class CategoryModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        Category.objects.create(category='Innovations', slug='innovations')

    def test_get_absolute_url(self):
        category = Category.objects.get(id=1)
        self.assertEqual(category.get_absolute_url(),
                         '/articles/category/innovations')

    def test_str_representation(self):
        category = Category.objects.get(id=1)
        self.assertEqual(str(category), 'Innovations')


class ArticleModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        category = Category.objects.create(category='Tech', slug='tech')
        Article.objects.create(
            title='Test Article',
            description='Test description',
            slug='test-article',
            main_page=True,
            category=category
        )

    def test_str_representation(self):
        article = Article.objects.get(id=1)
        self.assertEqual(str(article), 'Test Article')

    def test_get_absolute_url(self):
        article = Article.objects.get(id=1)
        self.assertIn('/test-article', article.get_absolute_url())