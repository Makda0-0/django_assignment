# blog/views.py
from django.http import HttpResponse
from django.views import View
from .models import Post



def hello_blog(request):
    return HttpResponse("Hello Blog")



class WelcomeCBV(View):
    def get(self, request):
        return HttpResponse("Welcome to Django CBV")


#Function-Based View - list all post titles
def post_titles(request):
    posts = Post.objects.all()
    if not posts.exists():
        return HttpResponse("No posts yet.")
    
    titles = "<br>".join([f"• {post.title}" for post in posts])
    return HttpResponse(f"<h2>Blog Posts</h2>{titles}")
