from django.urls import path
import student.views

urlpatterns = [
    path('courses/', student.views.courses, name='courses'),
    path('courses-details/', student.views.courses_detail, name='courses_details'),
]
