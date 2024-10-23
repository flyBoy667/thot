from django.conf import settings
from django.contrib.auth import login, logout, authenticate
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import permission_required
from django.contrib.auth.decorators import login_required

from authentication.forms import SignupForm, LoginForm
from professor.models import Professor
from student.models import Student


# Create your views here.


def redirect_login_user(user):
    if user.groups.filter(name='students').exists():
        return redirect('home')
    elif user.groups.filter(name='administrators').exists():
        return redirect('administrator')
    else:
        return HttpResponse('Error')


@login_required
@permission_required(['student.can_view_student_home'], raise_exception=True)
def home_page(request):
    return render(request, 'student/student_home.html')


def login_user(request):
    form = LoginForm()
    errors = None

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                if user.groups.filter(name='students').exists():
                    return redirect('home-student')
                elif user.groups.filter(name='administrators').exists():
                    return redirect('home-admin')
                elif user.groups.filter(name='professors').exists():
                    return redirect('login')
            else:
                errors = 'Login ou mot de passe incorrect'
    context = {
        'form': form,
        'errors': errors
    }
    return render(request, 'authentication/login.html', context=context)


def signup_page(request):
    form = SignupForm()
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            if user.role == user.PROFESSOR:
                Professor.objects.create(user=user)
            elif user.role == user.STUDENT:
                Student.objects.create(user=user)

            login(request, user)
            return redirect('home')
    return render(request, 'authentication/signup_page.html', {'form': form})


@login_required
def logout_user(request):
    logout(request)
    return redirect('login')
