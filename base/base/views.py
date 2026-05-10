from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegisterForm, ProfileUpdateForm
from django.contrib.auth.decorators import login_required

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Cont creat cu succes!")
            return redirect('admin:index') # Te trimite la admin după succes
    else:
        form = RegisterForm()
    
    return render(request, 'register.html', {'form': form})

from django.contrib.auth import logout # Importăm funcția de ieșire
from django.shortcuts import redirect # Importăm funcția de trimitere pe altă pagină

def logout_view(request):
    logout(request) # Serverul șterge "biscuitul" (session cookie)
    return redirect('login') # Trimitem omul înapoi la pagina de login
@login_required 
def profile_view(request):
    return render(request, 'profile.html')
@login_required
def edit_profile_view(request):
    if request.method == 'POST':
        # request.FILES este obligatoriu pentru poze!
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profilul a fost actualizat!")
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=request.user)
    
    return render(request, 'profile_edit.html', {'form': form})
