from django.shortcuts import render, redirect
from .forms import LoginForm, RegistrationForm, UserCustomRegistrationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout
from apps.common.utils import get_paginated_objects
from django.contrib.auth.decorators import login_required
import json, random, environs
from django.core.mail import send_mail


env = environs.Env()
env.read_env()
# Create your views here.

def show_login_page(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = LoginForm()
    context = {
        'form': form
    }
    return render(request, 'users/login.html', context)


def show_registration_page(request):
    # if request.method == 'POST':
    #     form = RegistrationForm(data=request.POST)
    #     if form.is_valid():
    #         form.save()
    #         return redirect('login')
    # else:
    #     form = RegistrationForm()

    if request.method == "POST":
        form = UserCustomRegistrationForm(data=request.POST)
        if form.is_valid():
            code = random.randint(100000, 999999)

            username = request.POST['username']
            first_name = request.POST['first_name']
            email = request.POST['email']
            data = json.dumps({'username': username, 'first_name': first_name, 'email': email, 'code': code})

            request.session['user_data'] = data
            request.session.save()

            send_mail(
                subject='Код подтверждения регистрации',
                message=f'Ваш код для регистрации на сайте: {code}',
                from_email=env.str('EMAIL_HOST_USER'),
                recipient_list=[email],
            )
            return redirect('verification')
    else:
        form = UserCustomRegistrationForm()

    context = {
        'form': form
    }

    return render(request, 'users/registration.html', context)


def code_verification(request):
    session_code = json.loads(request.session.get('user_data')).get('code')

    if request.method == 'POST':
        code = request.POST.get('verification')
        if int(session_code) == int(code):
            return redirect('confirm_password')
    return render(request, 'users/code_verification.html')


def confirm_password(request):
    user_data = json.loads(request.session.get('user_data'))
    if request.method == 'POST':
        password_1 = request.POST.get('password_1')
        password_2 = request.POST.get('password_2')
        if password_1 == password_2:
            user = User.objects.create(
                username = user_data.get('username'),
                first_name = user_data.get('first_name'),
                email = user_data.get('email'),
            )
            user.set_password(password_1)
            user.save()

            request.session.clear()
            return redirect('login')

    return render(request, 'users/user_password.html')


def _get_author_data(request, user):
    posts = user.posts.all()

    total_views = [post.views_quantity for post in posts]
    total_comments = [post.comments.count() for post in posts]
    total_likes = [post.likes.author.count() for post in posts]
    total_dislikes = [post.dislikes.author.count() for post in posts]
    posts = get_paginated_objects(request, posts, 3)

    context = {
        'user': user,
        'posts': posts,
        'total_views': sum(total_views),
        'total_comments': sum(total_comments),
        'total_likes': sum(total_likes),
        'total_dislikes': sum(total_dislikes),
    }
    return context

@login_required(login_url='login')
def show_profile_page(request):
    context = _get_author_data(request, request.user)
    return render(request, 'users/profile.html', context)


def show_author_profile_page(request, username):
    user = User.objects.get(username=username)
    context = _get_author_data(request, user)
    return render(request, 'users/profile.html', context)


def logout_user(request):
    logout(request)
    return redirect('home')