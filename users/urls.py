from django.urls import path
from .views import register_user, CustomTokenObtainPairView, logout_user

urlpatterns = [
    path('register/', register_user),
    path('login/', CustomTokenObtainPairView.as_view()),  
    path('logout/', logout_user),
]