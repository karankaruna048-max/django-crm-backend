from django.shortcuts import render,redirect

from pages.decorators import role_required
from .auth_forms import RegistrationForm, UserCreationForm
from django.contrib.auth.views import LoginView
from django.views.decorators.http import require_POST
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required


def register_view(request):

    if request.method == "POST":
        #form = UserCreationForm(request.POST)
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")

    else:
        form = RegistrationForm()

    return render(request,"pages/register.html",{"form":form})

class CustomLoginView(LoginView):

    template_name = "pages/login.html"

    redirect_authenticated_user = True

@require_POST
def logout_view(request):
    logout(request)
    return redirect("login")



@login_required
def dashboard_view(request):

    return render(
        request,
        "pages/dashboard.html",
        {
            "user": request.user
        }
    )

@role_required("Manager")
def manager_dashboard(request):

    return render(
        request,
        "pages/manager_dashboard.html"
    )


@role_required("Employee")
def employee_dashboard(request):

    return render(
        request,
        "pages/employee_dashboard.html"
    )