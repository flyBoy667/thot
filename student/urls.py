from django.urls import path
import student.views

urlpatterns = [
    path('courses/', student.views.courses, name='courses'),
]
