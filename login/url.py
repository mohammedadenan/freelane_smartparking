from django.urls import re_path
from login import views

urlpatterns=[
    re_path('login/',views.login),
    re_path('apps/',views.login_app.as_view())
]


