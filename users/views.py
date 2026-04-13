from django.contrib.auth import login
from django.shortcuts import redirect, render

from .forms import SignUpForm
from .models import StudentProfile, User


def signup(request):
    form = SignUpForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        if user.role == User.Role.STUDENT:
            StudentProfile.objects.get_or_create(user=user)
        login(request, user)
        return redirect('dashboard')
    return render(request, 'registration/signup.html', {'form': form})
