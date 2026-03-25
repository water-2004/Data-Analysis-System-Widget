"""Application configuration for analytics."""

from django.apps import AppConfig


class AnalyticsConfig(AppConfig):
    """Application config for analytics."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'analytics'
