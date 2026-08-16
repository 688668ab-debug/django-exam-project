from django.db import models

class Teacher(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    direction = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Group(models.Model):
    title = models.CharField(max_length=100)
    # При удалении учителя группа НЕ удаляется (SET_NULL)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name='groups')

    def __str__(self):
        return self.title

class Student(models.Model):
    full_name = models.CharField(max_length=100)
    age = models.IntegerField()
    # При удалении группы студент НЕ удаляется (SET_NULL)
    group = models.ForeignKey(Group, on_delete=models.SET_NULL, null=True, blank=True, related_name='students')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    def __str__(self):
        return self.full_name

class StudentMark(models.Model):
    # При удалении студента его оценки УДАЛЯЮТСЯ (CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='marks')
    subject = models.CharField(max_length=100)
    mark = models.IntegerField()