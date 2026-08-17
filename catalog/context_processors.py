from django.conf import settings


def site_info(request):
    """Makes basic library info available in every template."""
    return {
        'SITE_NAME': getattr(settings, 'SITE_NAME', 'Library'),
        'SITE_ADDRESS': getattr(settings, 'SITE_ADDRESS', ''),
        'SITE_PHONE': getattr(settings, 'SITE_PHONE', ''),
        'SITE_EMAIL': getattr(settings, 'SITE_EMAIL', ''),
        'SITE_HOURS': getattr(settings, 'SITE_HOURS', ''),
    }
