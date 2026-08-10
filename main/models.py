from django.db import models


class Teacher(models.Model):

    DIRECTION = [
        ('backend', 'Back-End'),
        ('frontend', 'Front-End'),
        ('smm', 'SMM'),
    ]

    full_name = models.CharField(max_length=100)
    direction = models.CharField(max_length=20, choices=DIRECTION)

    def __str__(self):
        return self.full_name


class Group(models.Model):

    name = models.CharField(max_length=100)

    mentor = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='groups'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Student(models.Model):

    full_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    avatar = models.ImageField(upload_to='students/', blank=True, null=True)

    group = models.ForeignKey(
        Group,
        on_delete=models.CASCADE,
        related_name='students'
    )

    def __str__(self):
        return self.full_name


class Mark(models.Model):
    subject = models.CharField(max_length=100)
    mark = models.IntegerField()

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='marks'
    )

    def __str__(self):
        return f"{self.subject} - {self.mark}"