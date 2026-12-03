from django.urls import path

from . import views

urlpatterns = [
    path('posts/', views.post_list, name='post_list'),
    path('posts/summary/', views.post_summary, name='post_summary')
]