from django.urls import path

from .views import course_detail, enroll, submit_quiz

urlpatterns = [
    path('<int:course_id>/', course_detail, name='course-detail'),
    path('<int:course_id>/enroll/', enroll, name='enroll-course'),
    path('module/<int:module_id>/quiz/', submit_quiz, name='submit-quiz'),
]
