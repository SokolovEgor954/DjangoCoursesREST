from django.db import models
from django.contrib.auth.models import AbstractUser

class Student(AbstractUser):
    email = models.EmailField(unique=True, verbose_name="Email")
    age = models.PositiveIntegerField(null=True, blank=True, verbose_name="Вік")
    phone = models.CharField(max_length=15, blank=True, verbose_name="Номер телефону")

    def __str__(self):
        return self.username

class Course(models.Model):
    title = models.CharField(max_length=150, verbose_name="Назва курсу")
    description = models.TextField(blank=True, verbose_name="Опис")

    def __str__(self):
        return self.title

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name="Студент", related_name="enrollments")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name ="Курс", related_name="enrollments")
    signup_date = models.DateTimeField(auto_now_add=True, verbose_name="Дата запису")

    class Meta:
        unique_together = [['student', 'course']]

    def __str__(self):
        return f"{self.student.username} -> {self.course.title}"