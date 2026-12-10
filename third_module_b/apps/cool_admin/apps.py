from django.apps import AppConfig
from django.contrib import admin


class CoolAdminConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.cool_admin'

    def ready(self):
        super().ready()
        admin.autodiscover()
