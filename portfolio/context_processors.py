# portfolio/context_processors.py
from .models import PersonalInfo

def personal_info(request):
    try:
        info = PersonalInfo.objects.first()
    except PersonalInfo.DoesNotExist:
        info = None
    return {'personal_info': info}