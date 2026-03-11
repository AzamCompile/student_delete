from django.shortcuts import render, redirect
from .models import Student


def student_create(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        course = request.POST.get("course")

        Student.objects.create(
            name=name,
            age=age,
            course=course
        )

        return redirect('student_list')

    return render(request, 'students/student_create.html')


def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {"students": students})