from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.models import User
from .forms import StudentForm
from .models import Student


def index(request):
    return render(request, "index.html")


def about(request):
    return render(request, "about.html")


def signin(request):

    import re

    if request.method == 'POST':
        username = (request.POST.get('username') or '').strip()
        email = (request.POST.get('email') or '').strip().lower()
        user = None

        if username and email:
            
            user = User.objects.filter(username__iexact=username, email__iexact=email).first()

            
            if not user:
                student = Student.objects.filter(name__iexact=username, email__iexact=email).first()
                if student:
                   
                    base = re.sub(r"[^a-z0-9]+", "", student.name.lower()) or f"student{student.id}"
                    uname = base
                   
                    if User.objects.filter(username=uname).exists():
                        uname = f"{base}{student.id}"

                    user, created = User.objects.get_or_create(username=uname, defaults={'email': student.email})
                    if created:
                        user.set_unusable_password()
                     
                        user.save()

        if user is not None:
           
            user.backend = 'django.contrib.auth.backends.ModelBackend'
            login(request, user)
            messages.success(request, f'Welcome, {user.get_username()}')
            return redirect('thanks')
        else:
            messages.error(request, 'No account matches that name and email. Check spelling or try signing up.')

    return render(request, 'signin.html')


def thanks(request):
    """Show a thank-you/profile card for the signed-in user."""
    if not request.user.is_authenticated:
        return redirect('signin')

    user = request.user
    # find the student by email (more robust than matching username)
    student = Student.objects.filter(email__iexact=user.email).first()
    return render(request, 'thanks.html', {'user': user, 'student': student})


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            students = Student.objects.all().order_by('id')
            return render(request, 'student_form.html', {'form': StudentForm(), 'saved': True, 'students': students})
    else:
        form = StudentForm()

    students = Student.objects.all().order_by('id')
    return render(request, 'student_form.html', {'form': form, 'students': students})


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    messages.success(request, "Student deleted successfully")
    return redirect('student_form')



def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully")
            return redirect('student_form')
    else:
        form = StudentForm(instance=student)

    return render(request, 'edit_student.html', {'form': form, 'student': student})


def page_not_found(request, exception):
    return render(request, 'Student/404.html', status=404)






