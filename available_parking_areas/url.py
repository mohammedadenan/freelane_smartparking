from django.urls import path
from available_parking_areas import views

urlpatterns=[
    path('post_available/',views.post_available),
    path('view/', views.view_available_parking),
    path('view_user/', views.view_available_parking_user),
    # url('post/', views.post_available.as_view()),
    path('pp/',views.view_apa.as_view()),
]