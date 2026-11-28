from django import forms
from django.utils import timezone
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["name", "email", "phone", "lawyer", "practice_area", "preferred_date", "message"]
        widgets = {
            "preferred_date": forms.DateInput(attrs={"type": "date"}),
            "message": forms.Textarea(attrs={"rows": 5, "placeholder": "Briefly describe your matter"}),
        }
        labels = {"lawyer": "Preferred lawyer (optional)", "practice_area": "Area of law (optional)"}

    def clean_preferred_date(self):
        d = self.cleaned_data["preferred_date"]
        if d < timezone.localdate():
            raise forms.ValidationError("Choose today or a future date.")
        if d.weekday() == 6:
            raise forms.ValidationError("The office is closed on Sundays. Choose another day.")
        return d
