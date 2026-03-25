"""Routing for analytics endpoints."""

from django.urls import path

from analytics import views


urlpatterns = [
    path('auth/login/', views.login_view, name='login'),
    path('filters/', views.filters_view, name='filters'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
]
