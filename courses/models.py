from django.db import models
from staff.models import Teacher
from students.models import Group

class Discipline(models.Model):
    title = models.CharField(max_length=50, verbose_name="Название дисциплины")
    code = models.CharField(max_length=15, default='000', verbose_name="Код дисциплины") # Добавлено
    duration = models.PositiveIntegerField(verbose_name="Длительность")
    curriculum = models.FileField(upload_to='curriculums/', blank=True, null=True, verbose_name="Учебный план")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    class Meta:
        verbose_name = "Дисциплина"
        ordering = ['-updated_at', '-created_at']

    def str(self):
        return self.title

class Course(models.Model):
    code = models.CharField(max_length=15, verbose_name="Код курса")
    about = models.CharField(max_length=200, blank=True, null=True, verbose_name="Описание")
    course_start = models.DateField(blank=True, null=True, verbose_name="Дата начала")
    course_end = models.DateField(blank=True, null=True, verbose_name="Дата завершения")
    discipline = models.ForeignKey(Discipline, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Дисциплина")
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='courses', verbose_name="Группа") # Добавлен related_name
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Преподаватель")

    class Meta:
        verbose_name = "Курс"
        ordering = ['discipline__code']
        indexes = [
            models.Index(fields=['code']),
            models.Index(fields=['discipline']),
            models.Index(fields=['group'])
        ]

    def str(self):
        return self.code