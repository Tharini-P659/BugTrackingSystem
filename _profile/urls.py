from django.urls import path, include
from _profile import views
from _profile.views import *

urlpatterns = [
    path('profile/', views.profileView, name="profile"),
    path('u/<str:username>', views.userView, name="view_profile"),
    path('password_change/', views.password_change),
    path('delete_account/', views.delete_account),
    path('StudentsViews',StudentsViews,name="StudentsViews"),
    path('userprofile',userprofile),
    path('profile1<karthiks>',profile1,name="profile1"),
    path('profile1/StudentsViews',StudentsViews),


]
