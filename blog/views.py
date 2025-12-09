# blog/views.py
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post

@login_required
def post_list(request):
    posts = Post.objects.filter(is_published=True)
    context = {'posts': posts, 'title': 'Blog'}
    return render(request, 'blog/post_list.html', context)

@login_required
def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id, is_published=True)
    context = {'post': post, 'title': post.title}
    return render(request, 'blog/post_detail.html', context)