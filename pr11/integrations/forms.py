from django import forms

from .models import ApiRequest, Integration


class IntegrationForm(forms.ModelForm):
    class Meta:
        model = Integration
        fields = ("service", "api_url", "key_configured")
        widgets = {
            "service": forms.Select(attrs={"class": "form-select"}),
            "api_url": forms.URLInput(attrs={"class": "form-control"}),
        }


class ApiRequestForm(forms.ModelForm):
    class Meta:
        model = ApiRequest
        fields = (
            "api",
            "user",
            "integration",
            "endpoint",
            "duration_ms",
            "method",
            "status_code",
        )
        widgets = {
            "endpoint": forms.TextInput(attrs={"class": "form-control"}),
            "duration_ms": forms.NumberInput(attrs={"class": "form-control", "min": 0}),
            "status_code": forms.NumberInput(attrs={"class": "form-control", "min": 100, "max": 599}),
        }

    def clean_status_code(self):
        status_code = self.cleaned_data["status_code"]
        if not 100 <= status_code <= 599:
            raise forms.ValidationError("Код ответа должен быть от 100 до 599.")
        return status_code

    def clean_duration_ms(self):
        duration_ms = self.cleaned_data["duration_ms"]
        if duration_ms < 0:
            raise forms.ValidationError("Время ответа не может быть отрицательным.")
        return duration_ms
