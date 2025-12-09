from django.shortcuts import render
from .models import Post

def post_list(request):
    # Get all published posts
    posts = Post.objects.filter(is_published=True)
    context = {
        'posts': posts,
        'title': 'Blog Posts',
    }
    return render(request, 'blog/post_list.html', context)

def post_detail(request, post_id):
    # Get a single post
    post = Post.objects.get(id=post_id, is_published=True)
    context = {
        'post': post,
        'title': post.title,
    }
    return render(request, 'blog/post_detail.html', context)