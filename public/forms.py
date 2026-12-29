from django import forms
from django.utils import timezone

from .models import Enquiry


class ContactForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ["name", "email", "phone", "message"]


class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ["name", "email", "phone", "preferred_date", "message"]
        widgets = {"preferred_date": forms.DateInput(attrs={"type": "date"})}

    def clean_preferred_date(self):
        date = self.cleaned_data["preferred_date"]
        if date and date < timezone.localdate():
            raise forms.ValidationError("Choose today or a later date.")
        return date


class AffordabilityForm(forms.Form):
    income = forms.IntegerField(min_value=0, label="Yearly household income (£)")
    debts = forms.IntegerField(min_value=0, label="Monthly debt payments (£)")
    deposit = forms.IntegerField(min_value=0, label="Deposit (£)")
