from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.hello_blog, name='hello'),
    path('welcome/', views.WelcomeCBV.as_view(), name='welcome'),
    path('posts/', views.post_titles, name='post-titles'),
]