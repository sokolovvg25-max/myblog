# -*- coding: utf-8 -*-
from django.shortcuts import render, redirect
from .forms import CommentForm
from django.views.generic import ListView, DateDetailView
from .models import Article, Category
from django.db.models import Q, F


class HomePageView(ListView):
    model = Article
    template_name = 'index.html'
    context_object_name = 'categories'

    def get_context_data(self, **kwargs):
        context = super(HomePageView, self).get_context_data(**kwargs)
        context['articles'] = Article.objects.filter(main_page=True)[:5]
        return context

    def get_queryset(self, *args, **kwargs):
        categories = Category.objects.all()
        return categories


class ArticleDetail(DateDetailView):
    model = Article
    template_name = 'article_detail.html'
    context_object_name = 'item'
    date_field = 'pub_date'
    query_pk_and_slug = True
    month_format = '%m'
    allow_future = True

    def get_context_data(self, *args, **kwargs):
        context = super(ArticleDetail, self).get_context_data(*args, **kwargs)
        try:
            context['images'] = context['item'].images.all()
        except Exception:
            pass
        context['comments'] = self.object.comments.filter(is_active=True)
        context['comment_form'] = CommentForm()
        Article.objects.filter(pk=self.object.pk).update(views=F('views') + 1)
        self.object.refresh_from_db()
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        if 'like' in request.POST:
            Article.objects.filter(pk=self.object.pk).update(likes=F('likes') + 1)
            return redirect(self.object.get_absolute_url())
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = self.object
            comment.save()
            return redirect(self.object.get_absolute_url())
        context = self.get_context_data(object=self.object)
        context['comment_form'] = form
        return self.render_to_response(context)

class ArticleList(ListView):
    model = Article
    template_name = 'articles_list.html'
    context_object_name = 'items'

    def get_context_data(self, *args, **kwargs):
        context = super(ArticleList, self).get_context_data(*args, **kwargs)
        try:
            context['category'] = Category.objects.get(
                slug=self.kwargs.get('slug'))
        except Exception:
            context['category'] = None
        return context

    def get_queryset(self, *args, **kwargs):
        articles = Article.objects.all()
        query = self.request.GET.get('q')
        if query:
            articles = articles.filter(
                Q(title__icontains=query) | Q(description__icontains=query)
            )
        return articles


class ArticleCategoryList(ArticleList):
    def get_queryset(self, *args, **kwargs):
        articles = Article.objects.filter(
            category__slug__in=[
                self.kwargs['slug']
            ]).distinct()
        return articles