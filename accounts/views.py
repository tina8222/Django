from django.shortcuts import render , redirect
from django.contrib.auth.models import User
from django.contrib import  messages
from .forms import UserRegestrationForms,UserLoginForm
from django.contrib.auth import authenticate , login , logout

def user_register(request):
    if request.method == 'POST':
        form = UserRegestrationForms(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = User.objects.create_user(username=cd['username'], email= cd['email'], password= cd['password'])
            messages.success(request, 'user registered successfully' , 'success')
            return redirect('home')

    else:
        form = UserRegestrationForms()
    return render(request , 'register.html', {'form' : form })



def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(request, username = cd['username'], password = cd['password'])
            if user is  not None:
                login(request,user)
                messages.success(request,'logged in successfully', 'success')
                return redirect('home')
            else:
                messages.error(request, 'username or password is wrong', 'danger')

    else:
        form = UserLoginForm()
    return render(request,'login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.success(request,'logged out is successfully', 'success')
    return redirect('home')


