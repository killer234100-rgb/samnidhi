from django.urls import path
from .views import (
    reject_loan,
    user_dashboard,
    request_loan,
    admin_dashboard,
    approve_loan,
    admin_analytics
)

urlpatterns = [
    path('dashboard/', user_dashboard, name='user_dashboard'),
    path('request-loan/', request_loan, name='request_loan'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path('approve/<int:loan_id>/', approve_loan, name='approve_loan'),
    path('analytics/', admin_analytics, name='admin_analytics'),
    path('reject/<int:loan_id>/', reject_loan, name='reject_loan'),
]