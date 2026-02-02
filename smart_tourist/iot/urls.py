from django.urls import path
from .views import logout_view, receive_data, latest_data
from django.contrib.auth.views import LogoutView
from .views import profile

urlpatterns = [
    path("receive/", receive_data),
    path("latest/", latest_data),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile, name='profile'),


]
