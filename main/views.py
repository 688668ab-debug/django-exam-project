from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Group
from .models import Student, Mark


def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {
        'students': students
    })


def student_detail(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        subject = request.POST.get('subject')
        mark = request.POST.get('mark')

        Mark.objects.create(
            student=student,
            subject=subject,
            mark=mark
        )

        return redirect('student_detail', id=id)

    return render(request, 'student_detail.html', {
        'student': student
    })


def student_create(request):
    groups = Group.objects.all()

    if request.method == "POST":
        Student.objects.create(
            full_name=request.POST.get('full_name'),
            age=request.POST.get('age'),
            group_id=request.POST.get('group'),
            avatar=request.FILES.get('avatar')
        )
        return redirect('student_list')

    return render(request, 'student_create.html', {
        'groups': groups
    })


def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    groups = Group.objects.all()

    if request.method == "POST":
        student.full_name = request.POST.get('full_name')
        student.age = request.POST.get('age')
        student.group_id = request.POST.get('group')

        if request.FILES.get('avatar'):
            student.avatar = request.FILES.get('avatar')

        student.save()
        return redirect('student_detail', id=student.id)

    return render(request, 'student_update.html', {
        'student': student,
        'groups': groups
    })


def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        return redirect('student_list')

    return render(request, 'student_delete.html', {
        'student': student
    })