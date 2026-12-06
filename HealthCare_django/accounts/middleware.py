from django.shortcuts import redirect
from django.contrib import messages
from django.urls import reverse
from django.utils.deprecation import MiddlewareMixin

class FlaskAuthMiddleware(MiddlewareMixin):
    """Middleware to check Flask API authentication token"""
    
    def process_view(self, request, view_func, view_args, view_kwargs):
        # Exempt login, logout, signup and public pages
        exempt_urls = [
            reverse('login'),
            reverse('logout'),
            reverse('signup'),
            reverse('index'),
            reverse('about'),
            reverse('contact'),
            reverse('blog'),
            reverse('forgot_password'),
        ]
        
        if request.path in exempt_urls or request.path.startswith('/static/') or request.path.startswith('/admin/'):
            return None
            
        # Check if user has Flask API token
        if 'auth_token' not in request.session and getattr(view_func, 'login_required', False):
            messages.error(request, "Please log in to access this page.")
            return redirect('login')
            
        return None