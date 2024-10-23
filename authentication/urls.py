from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
import authentication.views

urlpatterns = [
    path("home/", authentication.views.home_page, name="home"),
    # path("login/", LoginView.as_view(
    #     template_name="authentication/login.html", redirect_authenticated_user=True
    # ), name="login"),
    path("login/", authentication.views.login_user, name="login"),
    path('logout/', authentication.views.logout_user, name="logout"),
    path("signup/", authentication.views.signup_page, name="signup"),
]
