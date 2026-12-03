from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages


def login_view(request):

    if request.user.is_authenticated:
        return redirect('profile')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                next_url = request.POST.get('next') or request.GET.get('next') or 'profile'
                return redirect(next_url)
        messages.error(request, 'Неверный логин или пароль.')
    else:
        form = AuthenticationForm()

    return render(request, 'library/login.html', {'form': form})


@login_required
def profile_view(request):

    return render(request, 'library/profile.html', {'user': request.user})


def logout_view(request):

    logout(request)
    return redirect('login')