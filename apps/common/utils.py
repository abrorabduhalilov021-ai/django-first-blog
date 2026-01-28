from django.core.paginator import Paginator
from apps.main.models import Like, Dislike, PostPhoto


def insert_photos_in_post(post, request):
    for photo in request.FILES.getlist('photos'):
        PostPhoto.objects.create(
            post=post,
            image=photo
        )


def get_paginated_objects(request, objects, limit):

    objects = objects.order_by("-created_at")

    paginator = Paginator(objects, limit)
    page = request.GET.get('page')

    page_obj = paginator.get_page(page)
    return page_obj


def _create_like_dislike_for_post(post):
    try:
        post.likes
    except Exception as e:
        print(e.__class__)
        Like.objects.create(post=post)

    try:
        post.dislikes
    except Exception as e:
        print(e.__class__)
        Dislike.objects.create(post=post)