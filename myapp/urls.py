from django.urls import path
from .views import login, register, dashboard

app_name = 'myapp'

urlpatterns = [
    path('login/', login, name='login'),
    path('register/', register, name='register'),
    path('dashboard/', dashboard, name='dashboard'),
]
