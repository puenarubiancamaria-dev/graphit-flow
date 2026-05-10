from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser
from django.core.exceptions import ValidationError

class RegisterForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ("email", "first_name", "last_name", "role")

    def clean_password1(self):
        password = self.cleaned_data.get('password1')
        if len(password) < 8:
            raise ValidationError("Parola trebuie să aibă minim 8 caractere.")
        if not any(char.isdigit() for char in password):
            raise ValidationError("Parola trebuie să conțină cel puțin o cifră.")
        return password
    
class ProfileUpdateForm(forms.ModelForm):
    class Meta:
         model = CustomUser
         fields = ['first_name', 'last_name', 'bio', 'avatar']