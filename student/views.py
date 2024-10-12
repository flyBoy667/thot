from django.shortcuts import render


# Create your views here.

def courses(request):
    return render(request, 'student/cours.html')


def courses_detail(request):
    return render(request, 'student/courses-details.html')
