from django.urls import path
from .views import contribute_fund

urlpatterns = [
    path('contribute/', contribute_fund, name='contribute_fund'),
]
