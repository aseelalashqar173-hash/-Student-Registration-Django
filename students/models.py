from django.core.validators import RegexValidator, FileExtensionValidator
from django.db import models

name_validator = RegexValidator(
    regex=r"^[^\W\d_]+(?:\s+[^\W\d_]+)*$",
    message="Enter letters and spaces only. Numbers and symbols are not allowed.",
)
university_id_validator = RegexValidator(
    regex=r"^[12]\d{8}$",
    message="University ID must be exactly 9 digits and start with 1 or 2.",
)
national_id_validator = RegexValidator(
    regex=r"^[984]\d{8}$",
    message="ID Number must be exactly 9 digits and start with 9, 8, or 4.",
)
mobile_validator = RegexValidator(
    regex=r"^(059|056)\d{7}$",
    message="Mobile number must be 10 digits and start with 059 or 056.",
)

class Student(models.Model):
    full_name = models.CharField(max_length=150, validators=[name_validator], verbose_name="Full Name")
    university_id = models.IntegerField(
        unique=True, validators=[university_id_validator], verbose_name="University ID"
    )
    national_id = models.IntegerField(
        validators=[national_id_validator], verbose_name="ID Number"
    )
    mobile_number = models.CharField(max_length=10, validators=[mobile_validator], verbose_name="Mobile Number")
    address = models.CharField(max_length=150, verbose_name="Address")
    date_of_birth = models.DateField(verbose_name="Date of Birth")
    image = models.ImageField(
        upload_to="students/",
        validators=[FileExtensionValidator(allowed_extensions=["jpg", "png"])],
        verbose_name="Image",
    )

    class Meta:
        ordering = ["full_name"]
        verbose_name = "Student"
        verbose_name_plural = "Students"

    def __str__(self):
        return f"{self.full_name} ({self.university_id})"
