from django.shortcuts import render

from authentication.forms import SignupForm


# Create your views here.
def signup_page(request):
    form = SignupForm()
    if request.method == 'POST':
        pass
    return render(request, 'authentication/signup_page.html', {'form': form})
