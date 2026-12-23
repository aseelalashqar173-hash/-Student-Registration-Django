from django.db import migrations, models
import django.core.validators
import students.models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Student",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=150, validators=[django.core.validators.RegexValidator(regex=r"^[^\W\d_]+(?:\s+[^\W\d_]+)*$", message="Enter letters and spaces only. Numbers and symbols are not allowed.")], verbose_name="Full Name")),
                ("university_id", models.IntegerField(unique=True, validators=[django.core.validators.RegexValidator(regex=r"^[12]\d{8}$", message="University ID must be exactly 9 digits and start with 1 or 2.")], verbose_name="University ID")),
                ("national_id", models.IntegerField(validators=[django.core.validators.RegexValidator(regex=r"^[984]\d{8}$", message="ID Number must be exactly 9 digits and start with 9, 8, or 4.")], verbose_name="ID Number")),
                ("mobile_number", models.CharField(max_length=10, validators=[django.core.validators.RegexValidator(regex=r"^(059|056)\d{7}$", message="Mobile number must be 10 digits and start with 059 or 056.")], verbose_name="Mobile Number")),
                ("address", models.CharField(max_length=150, verbose_name="Address")),
                ("date_of_birth", models.DateField(verbose_name="Date of Birth")),
                ("image", models.ImageField(upload_to="students/", validators=[django.core.validators.FileExtensionValidator(allowed_extensions=["jpg", "png"])], verbose_name="Image")),
            ],
            options={"ordering": ["full_name"], "verbose_name": "Student", "verbose_name_plural": "Students"},
        ),
    ]
