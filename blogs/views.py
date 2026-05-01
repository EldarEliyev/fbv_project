from django.shortcuts import render
from.models import Post

def home_view(request):
    posts = Post.objects.all()

    context = {"post_list": posts,  "welcome_msg":  "Xeber Portalina xos gelmisiniz!"}

    return render(request,  'home.html',  context)