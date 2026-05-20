from django import forms
from .models import Registration
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = [
            'fullname',
            'gender',
            'qualification',
            'mobile',
            'email',
            'guardname',
            'city',
            'state',
            'country',
            'pin'
        ]