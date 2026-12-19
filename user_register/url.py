from django.urls import re_path
from user_register import views

urlpatterns=[
    re_path('user_reg/',views.user_registration),
    re_path('manage/', views.manage_user),
    re_path(r'accept/(?P<idd>\w+)', views.accept),
    re_path(r'reject/(?P<idd>\w+)', views.reject),
    re_path('view/', views.view_user),
    re_path('post/',views.user_register.as_view())
]


