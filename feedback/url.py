from django.urls import re_path
from feedback import views

urlpatterns=[
    re_path('post_feedback/',views.post_feedback),
    re_path('view/', views.view_feedback),
    re_path('post/',views.feedback.as_view())
]


