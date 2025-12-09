# pages/views.py
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    context = {
        'title': 'Home',
        'welcome': 'Welcome to My Secure Website! 🔒',
        'description': 'You have successfully logged in.',
    }
    return render(request, 'pages/home.html', context)

@login_required
def about(request):
    context = {
        'title': 'About',
        'name': request.user.username,
    }
    return render(request, 'pages/about.html', context)

@login_required
def contact(request):
    context = {'title': 'Contact'}
    return render(request, 'pages/contact.html', context)