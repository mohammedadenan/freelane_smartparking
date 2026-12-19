from django.urls import re_path
from traffic_updates import views

urlpatterns=[
    re_path('post_traffic/',views.post_traffic_updates),
    re_path('view_traffic/', views.view_traffic_updates),
    re_path('trafficupdates/',views.view_tp.as_view()),
]


