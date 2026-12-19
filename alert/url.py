from django.urls import path
from . import views

urlpatterns = [
    path('alert/',views.alert_user),
    path('police/',views.alert_db)
]