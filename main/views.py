from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from .models import Student, Group, Teacher, StudentMark


# ================= СТУДЕНТЫ =================
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


def student_detail(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        subject = request.POST.get('subject')
        mark = request.POST.get('mark')

        StudentMark.objects.create(
            student=student,
            subject=subject,
            mark=mark
        )
        return redirect('student_detail', id=id)

    return render(request, 'student_detail.html', {'student': student})


def student_create(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        age = request.POST.get('age')
        group_id = request.POST.get('group')
        avatar = request.FILES.get('avatar')

        group = Group.objects.get(id=group_id) if group_id else None

        Student.objects.create(
            full_name=full_name,
            age=age,
            group=group,
            avatar=avatar
        )
        return redirect('student_list')

    groups = Group.objects.all()
    return render(request, 'student_create.html', {'groups': groups})


def student_update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.full_name = request.POST.get('full_name')
        student.age = request.POST.get('age')
        student.group_id = request.POST.get('group') or None

        if request.FILES.get('avatar'):
            student.avatar = request.FILES.get('avatar')

        student.save()
        return redirect('student_detail', id=student.id)

    groups = Group.objects.all()
    return render(request, 'student_update.html', {
        'student': student,
        'groups': groups
    })


def student_delete(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        return redirect('student_list')

    return render(request, 'student_delete.html', {'student': student})


# ================= ГРУППЫ =================
def group_list(request):
    groups = Group.objects.annotate(student_count=Count('students'))
    
    total_groups = groups.count()
    studying_count = Student.objects.filter(group__isnull=False).count()
    not_studying_count = Student.objects.filter(group__isnull=True).count()

    context = {
        'groups': groups,
        'total_groups': total_groups,
        'studying_count': studying_count,
        'not_studying_count': not_studying_count,
    }
    return render(request, 'group_list.html', context)


def group_create(request):
    if request.method == "POST":
        title = request.POST.get('title')
        teacher_id = request.POST.get('teacher')
        Group.objects.create(title=title, teacher_id=teacher_id if teacher_id else None)
        return redirect('group_list')

    teachers = Teacher.objects.all()
    return render(request, 'group_form.html', {'teachers': teachers})


def group_update(request, id):
    group = get_object_or_404(Group, id=id)

    if request.method == "POST":
        group.title = request.POST.get('title')
        group.teacher_id = request.POST.get('teacher') or None
        group.save()
        return redirect('group_list')

    teachers = Teacher.objects.all()
    return render(request, 'group_form.html', {'group': group, 'teachers': teachers})


def group_delete(request, id):
    group = get_object_or_404(Group, id=id)

    if request.method == "POST":
        group.delete()
        return redirect('group_list')

    return render(request, 'group_delete.html', {'group': group})


# ================= УЧИТЕЛЯ =================
def teacher_list(request):
    teachers = Teacher.objects.all()
    return render(request, 'teacher_list.html', {'teachers': teachers})


def teacher_create(request):
    if request.method == "POST":
        Teacher.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            direction=request.POST.get('direction')
        )
        return redirect('teacher_list')

    return render(request, 'teacher_form.html')


def teacher_update(request, id):
    teacher = get_object_or_404(Teacher, id=id)

    if request.method == "POST":
        teacher.first_name = request.POST.get('first_name')
        teacher.last_name = request.POST.get('last_name')
        teacher.direction = request.POST.get('direction')
        teacher.save()
        return redirect('teacher_list')

    return render(request, 'teacher_form.html', {'teacher': teacher})


def teacher_delete(request, id):
    teacher = get_object_or_404(Teacher, id=id)

    if request.method == "POST":
        teacher.delete()
        return redirect('teacher_list')

    return render(request, 'teacher_delete.html', {'teacher': teacher})


def home(request):
    return render(request, 'home.html')