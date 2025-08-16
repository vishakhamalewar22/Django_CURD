from django.shortcuts import render, redirect, get_object_or_404 
from .models import Student 
# CREATE 
def add_student(request): 
    if request.method == "POST":
         name = request.POST.get("name") 
         email = request.POST.get("email") 
         age = request.POST.get("age") 
         Student.objects.create(name=name, email=email, age=age) 
         return redirect('list_students') 
    return render(request, 'add_student.html')
 # READ 
def list_students(request): 
    students = Student.objects.all() 
    return render(request, 'list_students.html', {'students': students})

# UPDATE 
def update_student(request, id): 
    student = get_object_or_404(Student, id=id) 
    if request.method == "POST": 
        student.name = request.POST.get("name") 
        student.email = request.POST.get("email") 
        student.age = request.POST.get("age") 
        student.save() 
        return redirect('list_students') 
    return render(request, 'update_student.html', {'student': student}) 

# DELETE
def delete_student(request, id): 
    student = get_object_or_404(Student, id=id) 
    student.delete() 
    return redirect('list_students')