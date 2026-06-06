from django.db import models
from django.conf import settings

class Teacher(models.Model):
    first_name = models.CharField(max_length=20, verbose_name="Имя")
    last_name = models.CharField(max_length=40, verbose_name="Фамилия")
    patronymic = models.CharField(max_length=40, blank=True, null=True, verbose_name="Отчество")
    account = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Аккаунт")

    class Meta:
        verbose_name = "Преподаватель"
        ordering = ['-last_name', '-first_name', '-patronymic']

    def str(self):
        return f"{self.last_name} {self.first_name}"

class Manager(models.Model):
    first_name = models.CharField(max_length=20, verbose_name="Имя")
    last_name = models.CharField(max_length=40, verbose_name="Фамилия")
    patronymic = models.CharField(max_length=40, blank=True, null=True, verbose_name="Отчество")
    account = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="Аккаунт")

    class Meta:
        verbose_name = "Менеджер"
        ordering = ['-last_name', '-first_name', '-patronymic']

    def str(self):
        return f"{self.last_name} {self.first_name}"