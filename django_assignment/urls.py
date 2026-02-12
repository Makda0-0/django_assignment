# django_assignment/urls.py

from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse


def simple_home(request):
    return HttpResponse("""
        <h1 style="color: navy; text-align: center; margin-top: 80px;">
            Welcome to My Blog Assignment
        </h1>
        <div style="text-align: center; font-size: 1.3em; line-height: 2;">
            <p>Quick links:</p>
            <a href="/blog/home/">→ Hello Blog (function-based view)</a><br>
            <a href="/blog/welcome/">→ Welcome to Django CBV (class-based view)</a><br>
            <a href="/blog/posts/">→ See all post titles</a><br><br>
            <a href="/admin/" style="color: darkgreen;">→ Go to Admin panel</a>
        </div>
        <p style="text-align: center; color: gray; margin-top: 100px;">
            Running on Django • Addis Ababa • 2026
        </p>
    """)


urlpatterns = [
    path('admin/', admin.site.urls),
    
  
    path('blog/', include('blog.urls')),
    

    path('', simple_home, name='home'),
]