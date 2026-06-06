from django.db import models
from django.conf import settings

class Group(models.Model):
    COURSE_CHOICES = [('1', '1'), ('2', '2'), ('3', '3'), ('4', '4'), ('5', '5'), ('6', '6')]
    name = models.CharField(max_length=15, verbose_name="Название")
    course = models.CharField(max_length=15, choices=COURSE_CHOICES, verbose_name="Курс")

    class Meta:
        verbose_name = "Учебная группа"
        ordering = ['course']
        indexes = [models.Index(fields=['course'])]

    def str(self):
        return self.name

class Student(models.Model):
    first_name = models.CharField(max_length=20, verbose_name="Имя")
    last_name = models.CharField(max_length=40, verbose_name="Фамилия")
    patronymic = models.CharField(max_length=40, blank=True, null=True, verbose_name="Отчество")
    account = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Аккаунт")
    group = models.ForeignKey(Group, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Группа")

    class Meta:
        verbose_name = "Студент"
        ordering = ['last_name', 'first_name']

    def str(self):
        return f"{self.last_name} {self.first_name}"