# accounts/middleware.py
from django.shortcuts import redirect
from django.urls import reverse
from django.conf import settings

class LoginRequiredMiddleware:
    """
    Middleware that requires a user to be authenticated to view any page
    except those specified in PUBLIC_URLS.
    """
    
    def __init__(self, get_response):
        self.get_response = get_response
        self.login_url = settings.LOGIN_URL
        
        # URLs that don't require authentication
        self.PUBLIC_URLS = [
            '/accounts/login/',
            '/accounts/register/',
            '/admin/login/',
            '/admin/logout/',
            '/static/',      # Static files
            '/media/',       # Media files
        ]

    def __call__(self, request):
        # Check if user is authenticated
        if not request.user.is_authenticated:
            current_path = request.path_info
            
            # Check if current path is public
            is_public_url = any(
                current_path.startswith(url) or 
                current_path == url.rstrip('/')
                for url in self.PUBLIC_URLS
            )
            
            # Also check for admin URLs (allow access to admin login)
            is_admin_url = current_path.startswith('/admin/')
            
            # If not public URL and not admin URL, redirect to login
            if not is_public_url and not is_admin_url:
                # Store the attempted URL to redirect back after login
                login_url = f"{self.login_url}?next={current_path}"
                return redirect(login_url)
        
        response = self.get_response(request)
        return response