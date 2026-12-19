from django.urls import re_path
from police_register import views

urlpatterns=[
    re_path('police/',views.police_registration),
    re_path('manage/',views.view_police),
    re_path(r'accept/(?P<idd>\w+)',views.accept),
    re_path(r'reject/(?P<idd>\w+)', views.reject),
    re_path('view_user/',views.view_user)
]


