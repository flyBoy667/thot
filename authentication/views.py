from django.contrib.auth import login, logout
from django.shortcuts import render, redirect

from authentication.forms import SignupForm


# Create your views here.
def home_page(request):
    return render(request, 'authentication/home_etudiant.html')


def signup_page(request):
    form = SignupForm()
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            login(request, user)
            return redirect('home')
    return render(request, 'authentication/signup_page.html', {'form': form})


def logout_user(request):
    logout(request)
    return redirect('login')
