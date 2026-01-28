from django.shortcuts import render, redirect
from .models import (
    HomeSlider,
    Category,
    Post,
    Comment,
    PostViewsCount,
    PostPhoto,
    PostReport
)

from django.core.paginator import Paginator

from apps.common.utils import (
    get_paginated_objects,
    _create_like_dislike_for_post,
    insert_photos_in_post
)

from django.contrib.auth.decorators import login_required
from .forms import PostForm, PostReportForm
from slugify import slugify
from django.views.generic import DeleteView, UpdateView

class PostDeleteView(DeleteView):
    model = Post
    template_name = 'main/post_confirm_delete.html'
    success_url = '/'
    slug_url_kwarg = 'post_slug'


class PostUpdateView(UpdateView):
    model = Post
    template_name = 'main/post_form.html'
    form_class = PostForm
    slug_url_kwarg = 'post_slug'
    # success_url = '/'

    def form_valid(self, form):
        self.object = form.save()
        self.object.slug = slugify(self.object.title)
        self.object.save()


        photos = PostPhoto.objects.filter(post=self.object)
        if not photos:
            insert_photos_in_post(self.object, self.request)
        else:
            for photo_object in photos:
                photo_object.delete()
            insert_photos_in_post(self.object, self.request)

        return super().form_valid(form)

    def get_context_data(self):
        context = super().get_context_data()
        context['page_title'] = 'Изменить пост'
        return context

# Create your views here.

def delete_comment(request, comment_id):
    Comment.objects.get(id=comment_id).delete()
    return redirect(request.META['HTTP_REFERER'])


def show_home_page(request):
    slides = HomeSlider.objects.all()

    posts = Post.objects.all()

    for post in posts:
        _create_like_dislike_for_post(post)

    posts = get_paginated_objects(request, posts, 3)

    context = {
        'slides': slides,
        'posts': posts,
    }
    return render(request, 'main/home.html', context)


def show_all_posts_page(request):
    sort = request.GET.get('sort', 'id')

    posts = Post.objects.all().order_by(sort)
    posts = get_paginated_objects(request, posts, 3)

    context = {
        'posts': posts,
    }
    return render(request, 'main/all_posts.html', context)


def show_articles_by_category_page(request, category_slug):
    sort = request.GET.get('sort', 'id')
    category = Category.objects.get(slug=category_slug)
    posts = Post.objects.filter(category=category).order_by(sort)
    context = {
        'category': category,
        'posts': posts
    }
    return render(request, 'main/all_posts.html', context)


def show_details_page(request, post_slug):
    post = Post.objects.get(slug=post_slug)

    post_rec = Post.objects.filter(category=post.category).exclude(slug=post_slug)
    post_rec_pagin = get_paginated_objects(request, post_rec, 3)

    user = request.user

    if request.method == 'POST':
        comment_text = request.POST.get('comment')
        Comment.objects.create(
            text=comment_text,
            post=post,
            author=user
        )
        return redirect('post_details', post_slug)

    if request.user.is_authenticated:
        viewed_post, viewed_post_created = PostViewsCount.objects.get_or_create(
            post=post,
            author=user
        )
        if viewed_post_created:
            post.views_quantity +=1
            post.save()

    context = {
        'post': post,
        'post_slug': post_slug,
        'posts': post_rec_pagin,
    }
    return render(request, 'main/details.html', context)


@login_required(login_url='login')
def create_post(request):
    if request.method == 'POST':
        form = PostForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            form = form.save(commit=False)
            form.author = request.user
            form.slug = slugify(form.title)
            form.save()

            insert_photos_in_post(form, request)
            return redirect('post_details', form.slug)
    else:
        form = PostForm()

    context = {
        'form': form,
        'page_title': 'Создать пост'
    }
    return render(request, 'main/post_form.html', context)


def add_like_or_dislikes(request, post_id, action):
    post = Post.objects.get(pk=post_id)

    if action == 'add_like':
        if request.user in post.likes.author.all():
            post.likes.author.remove(request.user.id)
        else:
            post.likes.author.add(request.user.id)
            post.dislikes.author.remove(request.user.id)
    elif action == 'add_dislike':
        if request.user in post.dislikes.author.all():
            post.dislikes.author.remove(request.user.id)
        else:
            post.dislikes.author.add(request.user.id)
            post.likes.author.remove(request.user.id)

    return redirect('post_details', post.slug)


@login_required(login_url='login')
def show_report_page(request, post_slug):
    post = Post.objects.get(slug=post_slug)

    if request.method == 'POST':
        form = PostReportForm(data=request.POST)
        if form.is_valid():
            form = form.save(commit=False)
            form.author = request.user
            form.post = post
            form.save()

            return redirect('home')
    else:
        form = PostReportForm()

    context = {
        'post': post,
        'form': form
    }
    return render(request, 'main/report.html', context)


from django.db.models import Q
def search(request):
    query = request.GET.get('q')
    if not query:
        posts = Post.objects.all()
    else:
        posts = Post.objects.filter(
            Q(title__iregex=query) | Q(short_description__iregex=query) | Q(full_description__iregex=query)
        )

    posts = get_paginated_objects(request, posts, 3)

    context = {
        'query': query,
        'posts': posts
    }
    return render(request, 'main/search.html', context)


def show_about_us_page(request):
    return render(request, 'main/about_us.html')