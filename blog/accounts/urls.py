from django.urls import path
from . import views
urlpatterns = [
    path('register/',views.register, name="Register"),
    path('login/', views.auth_login , name="Login")
    
]
