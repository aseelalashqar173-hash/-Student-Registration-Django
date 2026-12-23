from datetime import date
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from .forms import StudentRegistrationForm
from .models import Student

class StudentRegistrationTests(TestCase):
    def valid_data(self):
        buffer = BytesIO()
        Image.new("RGB", (2, 2), "white").save(buffer, format="PNG")
        image = SimpleUploadedFile("student.png", buffer.getvalue(), content_type="image/png")
        return {
            "full_name": "Sara Ahmad",
            "university_id": "123456789",
            "national_id": "987654321",
            "mobile_number": "0591234567",
            "address": "Nablus",
            "date_of_birth": "2005-05-10",
            "image": image,
        }

    def test_valid_student_form(self):
        data = self.valid_data()
        image = data.pop("image")
        form = StudentRegistrationForm(data=data, files={"image": image})
        self.assertTrue(form.is_valid(), form.errors)

    def test_university_id_must_start_with_one_or_two(self):
        data = self.valid_data()
        data["university_id"] = "323456789"
        image = data.pop("image")
        form = StudentRegistrationForm(data=data, files={"image": image})
        self.assertFalse(form.is_valid())
        self.assertIn("university_id", form.errors)

    def test_mobile_prefix_and_length(self):
        data = self.valid_data()
        data["mobile_number"] = "0571234567"
        image = data.pop("image")
        form = StudentRegistrationForm(data=data, files={"image": image})
        self.assertFalse(form.is_valid())
        self.assertIn("mobile_number", form.errors)
