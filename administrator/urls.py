from _curses_panel import panel

from django.urls import path
import administrator.views

urlpatterns = [
    path('home/', administrator.views.home_page, name='home-admin'),
]
