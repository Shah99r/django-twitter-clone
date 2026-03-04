from django.urls import path
from . import views

urlpatterns = [
    path('', views.tweet_list, name='tweet_list'),
    path('create/', views.tweet_create, name='tweet_create'),
    path('edit/<int:id>/', views.tweet_edit, name='tweet_edit'),
    path('delete/<int:id>/', views.del_tweet, name='del_tweet'),
    path('register/', views.register, name='register'),

]
