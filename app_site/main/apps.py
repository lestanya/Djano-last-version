from django.apps import AppConfig
from django_redis import exceptions

class MainConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'main'

    
