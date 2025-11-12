from django.shortcuts import render, redirect
from .models import Student, Professor, Facility

# Home page
def home(request):
    return render(request, 'home.html')

# --- Students ---
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        roll = request.POST['roll']
        email = request.POST['email']
        course = request.POST['course']
        Student.objects.create(name=name, roll_number=roll, email=email, course=course)
        return redirect('student_list')
    return render(request, 'add_student.html')

# --- Professors ---
def professor_list(request):
    professors = Professor.objects.all()
    return render(request, 'professors.html', {'professors': professors})

def add_professor(request):
    if request.method == 'POST':
        name = request.POST['name']
        dept = request.POST['department']
        email = request.POST['email']
        Professor.objects.create(name=name, department=dept, email=email)
        return redirect('professor_list')
    return render(request, 'add_professor.html')

# --- Facilities ---
def facility_list(request):
    facilities = Facility.objects.all()
    return render(request, 'facilities.html', {'facilities': facilities})

def add_facility(request):
    if request.method == 'POST':
        name = request.POST['name']
        desc = request.POST['description']
        Facility.objects.create(name=name, description=desc)
        return redirect('facility_list')
    return render(request, 'add_facility.html')

