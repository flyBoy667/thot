from django.shortcuts import render

from course.forms import CourseForm
from sector.forms import SectorForm
from sector.models import Sector


# Create your views here.

def home_page(request):
    sectors = Sector.objects.all()
    sector_form = SectorForm()
    course_form = CourseForm()

    if request.method == 'POST':
        sector_form = SectorForm(request.POST)
        if sector_form.is_valid():
            sector_form.save()

    context = {
        'sector_form': sector_form,
        'sectors': sectors,
        'course_form': course_form
    }
    return render(request, 'administrator/home.html', context=context)
