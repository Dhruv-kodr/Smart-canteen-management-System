from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name="index"),
    path('login/',views.login,name="login"),
    path('reg',views.reg,name='reg'),
    path('about',views.about,name='about'),
    path('adminlogin',views.adminlogin,name="adminlogin"),
    path('logout',views.logout,name="logout"),
    
]