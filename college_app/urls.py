from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('students/', views.student_list, name='student_list'),
    path('add_student/', views.add_student, name='add_student'),
    path('professors/', views.professor_list, name='professor_list'),
    path('add_professor/', views.add_professor, name='add_professor'),
    path('facilities/', views.facility_list, name='facility_list'),
    path('add_facility/', views.add_facility, name='add_facility'),
]
