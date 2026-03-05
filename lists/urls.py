from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('list/<int:list_id>/', views.list_detail, name='list_detail'),
    path('list/<int:list_id>/add/', views.add_item, name='add_item'),
    
    # AUTH PAGES
    path('login/', auth_views.LoginView.as_view(template_name='lists/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='lists/logged_out.html'), name='logout'),
    path('register/', views.register, name='register'),  # Custom register
]
