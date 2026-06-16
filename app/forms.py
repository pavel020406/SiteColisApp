from django import forms
from .models import Parcel

class RegisterParceForm(forms.ModelForm):
    class Meta:
        model = Parcel
        fields = ['adress_dep', 'adress_arrv', 'weigh']  