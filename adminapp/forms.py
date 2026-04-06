from django import forms
from .models import *
class UserForm(forms.ModelForm):
    class Meta:
        model = useraccount
        fields = ['firstname', 'lastname', 'email', 'Phonenumber', 'role','password',]

