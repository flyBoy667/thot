from django.shortcuts import render

from course.forms import CourseForm
from course.models import Course
from sector.forms import SectorForm
from sector.models import Sector


# Create your views here.

def home_page(request):
    sectors = Sector.objects.all()
    courses = Course.objects.all()

    sector_form = SectorForm()
    course_form = CourseForm()

    if request.method == 'POST':
        if 'add_sector' in request.POST:
            sector_form = SectorForm(request.POST)
            if sector_form.is_valid():
                sector_form.save()
        elif 'add_course' in request.POST:
            print('Please')
            course_form = CourseForm(request.POST)
            if course_form.is_valid():
                course_form.save()

    context = {
        'sector_form': sector_form,
        'sectors': sectors,
        'course_form': course_form,
        'courses': courses,
    }
    return render(request, 'administrator/home.html', context=context)
