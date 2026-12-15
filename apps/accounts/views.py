from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group

from apps.accounts.forms import RegisterForm


def register_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:profile')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            group, created = Group.objects.get_or_create(name='Customer')
            user.groups.add(group)
            return redirect('accounts:login')
    else:
        form = RegisterForm()
    context = {
        'form':form
    }
    return render(request, 'accounts/register.html', context)


@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html')