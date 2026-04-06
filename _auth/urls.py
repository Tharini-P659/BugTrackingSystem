from django.urls import path
from _auth import views
from _auth.views import *

urlpatterns = [
    path('', views.home, name="home"),
    path('forget/', views.forget),
    path('reset/', views.reset),
    path('logout/', views.logoutView, name="logout"),
    path('profile1/logout', views.logoutView, name="logout"),
    path('Login1',Login1),
    path('log',log),
    path('reg',reg),
    path('register1',register1),
    path('new',new),
    path('main',main),
    path('profile1/new',new),
    path('profile1/main',main),
]
