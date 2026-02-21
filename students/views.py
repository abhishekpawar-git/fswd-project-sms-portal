from django.shortcuts import render, get_object_or_404, redirect
from .models import *
from .forms import *
from django.db.models import Count

def student_list(request):
    qs = Student.objects.all()

    status = request.GET.get('status')
    if status:
        qs = qs.filter(status=status)

    return render(request,'student_list.html',{'students':qs})


def student_add(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request,'form.html',{'form':form,'title':'Add Student'})



def student_edit(request,id):
    obj = get_object_or_404(Student,id=id)
    form = StudentForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request,'form.html',{'form':form,'title':'Edit Student'})



def student_delete(request,id):
    Student.objects.get(id=id).delete()
    return redirect('student_list')


def student_detail(request,id):
    student = Student.objects.get(id=id)
    ach = Achievement.objects.filter(student=student)
    return render(request,'student_detail.html',{'s':student,'ach':ach})


def achievement_add(request):
    form = AchievementForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request,'form.html',{'form':form,'title':'Add Achievement'})



def achievement_status(request,id,status):
    obj = Achievement.objects.get(id=id)
    obj.status = status
    obj.save()
    return redirect('student_detail',obj.student.id)

def home(request):
    total = Student.objects.count()
    active = Student.objects.filter(status="Active").count()
    inactive = Student.objects.filter(status="Inactive").count()
    ach_count = Achievement.objects.count()

    return render(request,"home.html",{
        "total":total,
        "active":active,
        "inactive":inactive,
        "ach":ach_count
    })

