from django.urls import re_path
from temp import  views

urlpatterns=[

    re_path('home/', views.home),
    re_path('police_homepage/', views.police_homepage),
    re_path('admin_homepage/',views.admin_homepage),
    re_path('user_homepage/',views.user_homepage),


]
