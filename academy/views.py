from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import get_object_or_404, redirect, render
from .forms import CourseForm, StudentForm
from .models import Course, Student


def home(request):
    courses = Course.objects.all()
    return render(request, "academy/home.html", {"courses": courses})


def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug)
    students = course.students.all()
    return render(request, "academy/course_detail.html", {"course": course, "students": students})


def course_create(request):
    if not request.user.is_staff:
        messages.error(request, "Только админ может добавлять курсы!")
        return redirect("home")

    form = CourseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        course = form.save()
        messages.success(request, "Курс добавлен!")
        return redirect("course_detail", slug=course.slug)
    return render(request, "academy/form_page.html", {"form": form, "title": "Новый курс"})


def course_edit(request, slug):
    if not request.user.is_staff:
        messages.error(request, "Только админ может редактировать курсы!")
        return redirect("home")

    course = get_object_or_404(Course, slug=slug)
    form = CourseForm(request.POST or None, instance=course)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Курс обновлён!")
        return redirect("course_detail", slug=course.slug)
    return render(request, "academy/form_page.html", {"form": form, "title": "Редактировать курс"})


def course_delete(request, slug):
    if not request.user.is_staff:
        messages.error(request, "Только админ может удалять курсы!")
        return redirect("home")

    course = get_object_or_404(Course, slug=slug)
    if request.method == "POST":
        title = course.title
        course.delete()
        messages.warning(request, f"Курс «{title}» удалён!")
        return redirect("home")
    return render(request, "academy/confirm_delete_course.html", {"course": course})


def student_create(request, slug=None):
    if not request.user.is_staff:
        messages.error(request, "Только админ может добавлять студентов!")
        return redirect("home")

    initial = {}
    if slug:
        initial["course"] = get_object_or_404(Course, slug=slug)

    form = StudentForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        student = form.save()
        messages.success(request, "Студент добавлен!")
        return redirect("course_detail", slug=student.course.slug)
    return render(request, "academy/form_page.html", {"form": form, "title": "Новый студент"})


def student_edit(request, pk):
    if not request.user.is_staff:
        messages.error(request, "Только админ может редактировать студентов!")
        return redirect("home")

    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Студент обновлён!")
        return redirect("course_detail", slug=student.course.slug)
    return render(request, "academy/form_page.html", {"form": form, "title": "Редактировать студента"})


def student_delete(request, pk):
    if not request.user.is_staff:
        messages.error(request, "Только админ может удалять студентов!")
        return redirect("home")

    student = get_object_or_404(Student, pk=pk)
    slug = student.course.slug
    if request.method == "POST":
        student.delete()
        messages.warning(request, "Студент удалён!")
        return redirect("course_detail", slug=slug)
    return render(request, "academy/confirm_delete.html", {"student": student})


def login_view(request):
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        messages.success(request, "Вы вошли в систему!")
        return redirect("home")
    return render(request, "academy/login.html", {"form": form})


def logout_view(request):
    logout(request)
    messages.info(request, "Вы вышли из системы.")
    return redirect("home")