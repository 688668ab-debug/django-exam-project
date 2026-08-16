from django.contrib import admin
from .models import Student, Group, Teacher, StudentMark


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'direction')
    search_fields = ('first_name', 'last_name')


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('title', 'teacher')
    list_filter = ('teacher',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'age', 'group')
    list_filter = ('group',)
    search_fields = ('full_name',)


@admin.register(StudentMark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'mark')
    list_filter = ('subject', 'student')