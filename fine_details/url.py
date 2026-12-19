from django.urls import re_path
from fine_details import views

urlpatterns=[
    re_path('post_fine/',views.post_fine),
    re_path('view/', views.view_fine),
    re_path('viewfine/',views.view_fd.as_view())
]


