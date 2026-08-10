from django.contrib import admin
from .models import Teacher, Group, Student, Mark


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'direction')
    search_fields = ('full_name',)


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'mentor', 'created_at')
    search_fields = ('name',)
    list_filter = ('mentor',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'age', 'group')
    search_fields = ('full_name',)
    list_filter = ('group',)


@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'subject', 'mark')
    list_filter = ('subject',)