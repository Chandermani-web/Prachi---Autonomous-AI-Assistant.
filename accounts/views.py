from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import ProfileForm, RegisterForm


def register(request):
    form=RegisterForm(request.POST or None)
    if request.method=="POST" and form.is_valid():
        user=form.save(); login(request,user); return redirect("dashboard")
    return render(request,"accounts/register.html",{"form":form})
@login_required
def profile(request):
    profile=request.user.profile
    form=ProfileForm(request.POST or None, instance=profile)
    if request.method=="POST" and form.is_valid(): form.save(); return redirect("profile")
    return render(request,"accounts/profile.html",{"form":form})
