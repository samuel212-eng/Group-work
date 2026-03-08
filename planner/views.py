from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render,redirect
from django.contrib.auth import login as auth_login

# Create your views here.
@login_required
def index(request):
    user = User.objects.all()
    return render(request,'index.html',{'user':user})


def sign_up(request):
    if request.method == 'POST':
        first_name = request.POST['first name']
        last_name = request.POST['last name']
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

# checking if passwords match
        if password1 != password2:
            messages.error(request,'Passwords do not match')
            return render(request,'sign_up.html')

        # checking whether username exists
        if User.objects.filter(username=username).exists():
            messages.error(request,'Username already exists')
            return render(request,'sign_up.html')

        # checking if email is already registered
        if User.objects.filter(email=email).exists():
            messages.error(request,'Email already exists')
            return render(request,'sign_up.html')

        user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,email=email)
        user.save()
        messages.success(request,'User created successfully')
        return redirect('index')

    return render(request,'index.html')

def log_in(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request,user)
            return redirect('index')
        else:
            messages.error(request,'Invalid Credentials')
            return redirect('sign_in')
    return render(request,'log_in.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('index')