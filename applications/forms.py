from django import forms

from .models import Application


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["company", "city", "status", "applied_on", "interview_on", "job_link", "notes"]
        widgets = {
            "applied_on": forms.DateInput(attrs={"type": "date"}),
            "interview_on": forms.DateInput(attrs={"type": "date"}),
        }