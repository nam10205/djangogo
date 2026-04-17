from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('set-theme/<str:theme>/', views.set_theme, name='set-theme'),
    path('login/', views.login_view, name='login'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.logout_view, name='logout'),
]