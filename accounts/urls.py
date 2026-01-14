from django.urls import path
from .views import (
    home,
    logout_view,
    register,
    login_view,
    admin_login,
    admin_register,
    manage_groups,
    logout_view,
)

urlpatterns = [
    path('', home, name='home'),
    path('login/', login_view, name='login'),
    path('register/', register, name='register'),
    path('admin-login/', admin_login, name='admin_login'),
    path('admin-register/', admin_register, name='admin_register'),
    path('manage-groups/', manage_groups, name='manage_groups'),
    path('logout/', logout_view, name='logout'),
]
