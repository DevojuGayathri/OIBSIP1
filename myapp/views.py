from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate

def login(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('myapp:dashboard')
        else:
            return render(request, 'myapp/login.html', {'error': 'Invalid credentials'})
    return render(request, 'myapp/login.html')
 
def register(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()
        
        if not username or not password:
            return render(request, 'myapp/register.html', {'error': 'Username and password are required'})
        
        try:
            if User.objects.filter(username=username).exists():
                return render(request, 'myapp/register.html', {'error': 'Username already exists'})
            user = User.objects.create_user(username=username, password=password)
            auth_login(request, user)
            return redirect('myapp:dashboard')
        except Exception as e:
            return render(request, 'myapp/register.html', {'error': 'Registration failed. Please try again.'})
    return render(request, 'myapp/register.html')

@login_required(login_url='myapp:login')
def dashboard(request):
    return render(request, 'dashboard.html', {'user': request.user})
