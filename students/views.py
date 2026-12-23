from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import StudentRegistrationForm
from .models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request, "students/student_list.html", {"students": students})

def student_create(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Student registered successfully.")
            return redirect("student_list")
    else:
        form = StudentRegistrationForm()
    return render(request, "students/student_form.html", {"form": form})
