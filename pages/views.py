from django.shortcuts import render

def home(request):
    context = {
        'title': 'Home',
        'welcome': 'Welcome to My Django Website! 🚀',
        'description': 'This is my first Django project built from scratch.',
    }
    return render(request, 'pages/home.html', context)

def about(request):
    context = {
        'title': 'About Me',
        'name': 'Your Name',
        'bio': 'I am learning Django web development. This website is my practice project to master Python and Django.',
        'skills': ['Python', 'Django', 'HTML/CSS', 'JavaScript', 'SQL'],
    }
    return render(request, 'pages/about.html', context)

def contact(request):
    context = {
        'title': 'Contact',
        'email': 'kiprotichhalan@gmail.com',
        'github': 'https://github.com/halankiprotich',
    }
    return render(request, 'pages/contact.html', context)