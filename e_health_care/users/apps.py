import contextlib

from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class UsersConfig(AppConfig):
    name = "e_health_care.users"
    verbose_name = _("Users")

    def ready(self):
        with contextlib.suppress(ImportError):
            import e_health_care.users.signals  # noqa: F401
