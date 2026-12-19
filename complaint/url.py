from django.urls import re_path
from complaint import views

urlpatterns=[
    re_path('post/', views.post_complaints),
    re_path(r'reply/(?P<idd>\w+)', views.reply_complaint_admin),
    re_path('view/', views.view_complaint),
    re_path('view_reply/', views.view_reply),
    # url('post/', views.post_complaints.as_view()),
    re_path('rp/',views.view_cmp.as_view()),
    re_path('comp/',views.Complaint.as_view())
    ]




