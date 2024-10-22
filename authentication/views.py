from django.contrib.auth import login, logout
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from authentication.forms import SignupForm
from professor.models import Professor
from student.models import Student


# Create your views here.
@login_required
def home_page(request):
    return render(request, 'student/student_home.html')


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


def logout_user(request):
    logout(request)
    return redirect('login')
