from _curses_panel import panel

from django.urls import path
import student.views

urlpatterns = [
    path('courses/', student.views.courses, name='courses'),
    path('courses-details/', student.views.courses_detail, name='courses_details'),
    path('open-ai-response/', student.views.open_ai_response, name='open_ai_response'),
]
