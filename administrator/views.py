from django.shortcuts import render
from django.contrib.auth.decorators import login_required, permission_required

from course.forms import CourseForm
from course.models import Course
from sector.forms import SectorForm
from sector.models import Sector
from student.forms import StudentSectorForm


# Create your views here.

@login_required
@permission_required('administrator.can_view_admin_dashboard', raise_exception=True)
def home_page(request):
    sectors = Sector.objects.all()
    courses = Course.objects.all()
    sector_form = SectorForm()
    course_form = CourseForm()
    student_to_sector_form = StudentSectorForm()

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
        elif 'student_to_sector' in request.POST:
            student_to_sector_form = StudentSectorForm(request.POST)
            if student_to_sector_form.is_valid():
                sector = student_to_sector_form.cleaned_data['sector']
                students = student_to_sector_form.cleaned_data['students']
                for student in students:
                    student.sector = sector
                    student.save()
                    print("yes")

    context = {
        'sector_form': sector_form,
        'sectors': sectors,
        'course_form': course_form,
        'courses': courses,
        'student_to_sector_form': student_to_sector_form
    }
    return render(request, 'administrator/admin_dashboard.html', context=context)
