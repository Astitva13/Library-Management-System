from django.urls import path
from . import views

urlpatterns = [
    path('active-loans/', views.active_loans, name='active_loans'),
    path('issue/', views.issue_book_view, name='issue_book'),
    path('return/<int:loan_id>/', views.return_book_view, name='return_book'),
    path('issue/', views.issue_book_view, name='issue_book'),
]
