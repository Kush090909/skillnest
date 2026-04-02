from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView
from .views import register_user, CustomTokenObtainPairView , logout_user


urlpatterns = [
    path('register/', register_user),
    path('login/', TokenObtainPairView.as_view()),
    path('login/', CustomTokenObtainPairView.as_view()),
    path('logout/', logout_user),
]