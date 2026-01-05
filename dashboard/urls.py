from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_redirect, name='dashboard'),
    path('user/', views.user_dashboard, name='user_dashboard'),
    path('librarian/', views.librarian_dashboard, name='librarian_dashboard'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
]
