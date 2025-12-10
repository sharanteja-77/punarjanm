from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login
from django.contrib import messages
from django.http import JsonResponse

def signup(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("signup")

        # Create user and save to SQLite
        user = User.objects.create_user(
            username=username,
            password=password,
        )
        user.first_name = fullname
        user.save()

        return redirect("login")

    return render(request, "signup.html")



def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid login details")
            return redirect("login")

    return render(request, "login.html")

def test_api(request):
    return JsonResponse({"message": "Backend Working!"})
