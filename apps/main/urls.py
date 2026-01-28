from django.urls import path
from . import views

urlpatterns = [
    path('', views.show_home_page, name='home'),
    path('all_posts/', views.show_all_posts_page, name='all_posts_page'),
    path('all_posts/categories/<slug:category_slug>/', views.show_articles_by_category_page, name='posts_category'),
    path('all_posts/<slug:post_slug>/', views.show_details_page, name='post_details'),
    path('create/', views.create_post, name='create-post'),
    path('all_posts/<slug:post_slug>/delete/', views.PostDeleteView.as_view(), name='delete-post'),
    path('all_posts/<slug:post_slug>/update/', views.PostUpdateView.as_view(), name='update-post'),
    path('comments/<int:comment_id>/', views.delete_comment, name='comment_delete'),
    path('all_posts/<int:post_id>/<str:action>/', views.add_like_or_dislikes, name='vote'),
    path('all_posts/<slug:post_slug>/report/', views.show_report_page, name='report'),
    path('search/', views.search, name='search'),
    path('about_us/', views.show_about_us_page, name='about_us')
]