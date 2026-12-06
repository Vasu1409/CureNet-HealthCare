from django import template
from django.db.models import Sum

register = template.Library()


@register.simple_tag(takes_context=True)
def is_flask_authenticated(context):
    """Check if a user is authenticated with the Flask API."""
    request = context['request']
    return 'auth_token' in request.session


@register.simple_tag(takes_context=True)
def get_flask_user(context):
    """Get the current Flask API user data."""
    request = context['request']
    return request.session.get('user_data', {})


@register.simple_tag
def get_flask_user_field(request, field_name):
    """Return a single field from the Flask session user payload."""
    user_data = request.session.get('user_data', {})
    return user_data.get(field_name, 'Guest')


@register.simple_tag(takes_context=True)
def get_cart_count(context):
    """Return total medicine item quantity in the authenticated user's cart."""
    request = context.get('request')
    if not request or not getattr(request, 'user', None) or not request.user.is_authenticated:
        return 0
    from healthcare.models import CartItem
    total = CartItem.objects.filter(patient=request.user).aggregate(total=Sum('quantity'))['total']
    return total or 0


@register.filter
def get_item(mapping, key):
    """Safely fetch a key from a dict inside templates."""
    if not mapping:
        return 0
    return mapping.get(key, 0)