from django.urls import path
from . import views

urlpatterns = [
    path('', views.hello, name='home'),
    path('', views.login_view, name='login'),
    path('hello/', views.hello, name='hello'),
    path('register/', views.register, name='register'),
    path('update/<int:id>/', views.upda, name='update_record'),
    path('delete/<int:id>/', views.dell, name='delete_record'),
]
urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
]