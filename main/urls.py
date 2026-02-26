from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('send-request/<int:project_id>/', views.send_request, name='send_request'),

    path('members/', views.members, name='members'),
    path('profile/<str:username>/', views.profile, name='profile'),
]