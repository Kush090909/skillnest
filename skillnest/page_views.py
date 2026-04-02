from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def login_page(request):
    return render(request, 'login.html')

def register_page(request):
    return render(request, 'register.html')

def courses_page(request):
    return render(request, 'courses.html')

def course_detail_page(request, pk):
    return render(request, 'course_detail.html', {'course_id': pk})

def dashboard_page(request):
    return render(request, 'dashboard.html')

def admin_dashboard_page(request):
    return render(request, 'admin_dashboard.html')