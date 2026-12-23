from django import forms
from django.core.exceptions import ValidationError
from .models import Student

class StudentRegistrationForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "full_name", "university_id", "national_id", "mobile_number",
            "address", "date_of_birth", "image",
        ]
        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter full name"}),
            "university_id": forms.NumberInput(attrs={"class": "form-control", "placeholder": "9 digits"}),
            "national_id": forms.NumberInput(attrs={"class": "form-control", "placeholder": "9 digits"}),
            "mobile_number": forms.TextInput(attrs={"class": "form-control", "placeholder": "059xxxxxxx or 056xxxxxxx"}),
            "address": forms.TextInput(attrs={"class": "form-control", "maxlength": "150", "placeholder": "Enter address"}),
            "date_of_birth": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "image": forms.ClearableFileInput(attrs={"class": "form-control", "accept": ".jpg,.png,image/jpeg,image/png"}),
        }
        error_messages = {
            "university_id": {"unique": "This University ID is already registered."},
            "address": {"max_length": "Address must not exceed 150 characters."},
        }

    def clean_image(self):
        image = self.cleaned_data.get("image")
        if image:
            ext = image.name.rsplit(".", 1)[-1].lower() if "." in image.name else ""
            if ext not in {"jpg", "png"}:
                raise ValidationError("Only .jpg or .png images are allowed.")
            content_type = getattr(image, "content_type", "")
            if content_type and content_type not in {"image/jpeg", "image/png"}:
                raise ValidationError("The uploaded file must be a JPG or PNG image.")
        return image
