from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect
from .forms import RegisterUser, LoginForm
from django.contrib.auth import authenticate, login
# Create your views here.
def register(request):
    if request.user.is_authenticated:
        return HttpResponseRedirect('/')
    else:
        if request.method == 'POST':
            form = RegisterUser(request.POST)
            if form.is_valid():
                form.save()
                return redirect('index')
            else:
                return HttpResponse("Form is not valid")
        else:
            form = RegisterUser()
        
        return render(request, "accounts/register.html",{"form":form}) 

def auth_login(request):
    if request.user.is_authenticated:
        return HttpResponseRedirect('/')
    else:
        if request.method == 'POST':
            form = LoginForm(request=request, data = request.POST)
            if form.is_valid():
                username = form.cleaned_data['username']
                password = form.cleaned_data['password']        
                user = authenticate(username=username, password=password)
                if user is not None:
                    login(request, user)
                    return HttpResponseRedirect('/')
        else:
            form = LoginForm
        
        return render(request, "accounts/login.html",{'form':form})