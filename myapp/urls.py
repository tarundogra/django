from django.urls import path
from django.views.generic.base import RedirectView
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('students/add/', views.add_student, name='add_student'),
    path('student_form/', views.add_student, name='student_form'),
    path('signin/student_form/', RedirectView.as_view(pattern_name='student_form', permanent=False), name='signin_student_form'),
    path('thanks/', views.thanks, name='thanks'),
    path('signin/', views.signin, name='signin'),
    path('delete_student/<int:id>/', views.delete_student, name='delete_student'),
    path('edit_student/<int:id>/', views.edit_student, name='edit_student'),
    
]
