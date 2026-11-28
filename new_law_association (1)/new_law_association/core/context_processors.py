from django.conf import settings


def firm(request):
    return {"FIRM": settings.FIRM}
