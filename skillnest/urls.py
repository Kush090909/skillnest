"""
URL configuration for skillnest project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from .import page_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('users.urls')),
    path('api/courses/', include('courses.urls')),
    path('api/enrollments/', include('enrollments.urls')),
    path('', page_views.index, name='home'),
    path('login/', page_views.login_page, name='login'),
    path('register/', page_views.register_page, name='register'),
    path('courses/', page_views.courses_page, name='courses'),
    path('courses/<int:pk>/', page_views.course_detail_page, name='course_detail'),
    path('dashboard/', page_views.dashboard_page, name='dashboard'),
    path('admin-dashboard/', page_views.admin_dashboard_page, name='admin_dashboard'),
]
