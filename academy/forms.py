from django import forms
from .models import Course, Student


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "slug", "description", "duration"]


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["course", "name", "phone", "score"]