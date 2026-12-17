from django.db import models


class Course(models.Model):
    title = models.CharField("Название курса", max_length=100)
    slug = models.SlugField("Slug", unique=True)
    description = models.TextField("Описание")
    duration = models.IntegerField("Месяцев", default=6)

    def __str__(self):
        return self.title


class Student(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="students", verbose_name="Курс")
    name = models.CharField("Имя студента", max_length=120)
    phone = models.CharField("Телефон", max_length=30)
    score = models.IntegerField("Балл", default=0)

    def __str__(self):
        return self.name