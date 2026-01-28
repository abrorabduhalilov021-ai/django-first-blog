from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.show_login_page, name='login'),
    path('registration/', views.show_registration_page, name='registration'),
    path('profile/<str:username>/', views.show_author_profile_page, name='author_profile'),
    path('profile/', views.show_profile_page, name='profile'),
    path('logout/', views.logout_user, name='logout'),
    path('verification/', views.code_verification, name='verification'),
    path('password/confirm/', views.confirm_password, name='confirm_password')
]