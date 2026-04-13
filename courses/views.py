from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.shortcuts import get_object_or_404, redirect, render

from adaptive_engine.logic import adaptive_message, concept_unlocked
from adaptive_engine.ml_models import predict_failure_probability
from users.models import StudentProfile, User

from .models import (
    Choice,
    ConceptNode,
    Course,
    Enrollment,
    Module,
    Question,
    QuestionResponse,
    Quiz,
    QuizAttempt,
    StudentConceptMastery,
    UserActivity,
)


@login_required
def dashboard(request):
    if request.user.role == User.Role.TEACHER:
        courses = Course.objects.filter(teacher=request.user)
        at_risk = []
        for course in courses:
            students = User.objects.filter(enrollments__course=course).distinct()
            for student in students:
                attempts = QuizAttempt.objects.filter(student=student, quiz__module__course=course)
                avg = attempts.aggregate(avg=Avg('score'))['avg'] or 0
                if avg < 55 and attempts.exists():
                    at_risk.append((student, course, round(avg, 1)))
        return render(request, 'dashboard/teacher_dashboard.html', {'courses': courses, 'at_risk': at_risk})

    enrollments = Enrollment.objects.filter(student=request.user).select_related('course')
    attempts = QuizAttempt.objects.filter(student=request.user)
    quiz_scores = list(attempts.values_list('score', flat=True))
    activity_count = UserActivity.objects.filter(student=request.user).count()
    probability = predict_failure_probability(quiz_scores, activity_count, avg_watch_ratio=0.75)

    profile, _ = StudentProfile.objects.get_or_create(user=request.user)
    daily_goal = 'Focus on your weakest topic today and complete one quiz.'

    return render(
        request,
        'dashboard/student_dashboard.html',
        {
            'enrollments': enrollments,
            'failure_probability': int(probability * 100),
            'daily_goal': daily_goal,
            'profile': profile,
        },
    )


@login_required
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    modules = Module.objects.filter(course=course).select_related('concept')

    concepts = []
    if request.user.role == User.Role.STUDENT:
        for node in ConceptNode.objects.filter(course=course):
            concepts.append(
                {
                    'node': node,
                    'unlocked': concept_unlocked(request.user, node),
                    'message': adaptive_message(request.user, node),
                }
            )

    return render(request, 'courses/course_detail.html', {'course': course, 'modules': modules, 'concepts': concepts})


@login_required
def submit_quiz(request, module_id):
    module = get_object_or_404(Module, id=module_id)
    quiz = get_object_or_404(Quiz, module=module)

    if request.method == 'POST':
        questions = Question.objects.filter(quiz=quiz)
        correct = 0
        attempt = QuizAttempt.objects.create(student=request.user, quiz=quiz)

        for q in questions:
            choice_id = request.POST.get(f'question_{q.id}')
            if not choice_id:
                continue
            choice = get_object_or_404(Choice, id=choice_id, question=q)
            QuestionResponse.objects.create(attempt=attempt, question=q, selected_choice=choice)
            if choice.is_correct:
                correct += 1

        total = max(1, questions.count())
        score = (correct / total) * 100
        attempt.score = score
        attempt.save(update_fields=['score'])

        concept = module.concept
        if concept:
            StudentConceptMastery.objects.update_or_create(
                student=request.user, concept=concept, defaults={'score': score}
            )

        profile, _ = StudentProfile.objects.get_or_create(user=request.user)
        profile.xp_points += 50 if score >= quiz.pass_score else 10
        profile.save(update_fields=['xp_points'])

        messages.info(request, f'Quiz submitted. Score: {score:.0f}%')
        return redirect('course-detail', course_id=module.course.id)

    return render(request, 'courses/quiz.html', {'module': module, 'quiz': quiz})


@login_required
def enroll(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    Enrollment.objects.get_or_create(student=request.user, course=course)
    messages.success(request, f'Enrolled in {course.title}.')
    return redirect('dashboard')
