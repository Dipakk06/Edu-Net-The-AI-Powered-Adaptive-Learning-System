from django.core.management.base import BaseCommand

from courses.models import Choice, ConceptNode, Course, Module, Question, Quiz
from users.models import StudentProfile, User


class Command(BaseCommand):
    help = 'Seed demo data for Edu-Net'

    def handle(self, *args, **options):
        teacher, _ = User.objects.get_or_create(username='teacher1', defaults={'role': User.Role.TEACHER})
        teacher.set_password('pass1234')
        teacher.save()

        student, _ = User.objects.get_or_create(username='student1', defaults={'role': User.Role.STUDENT})
        student.set_password('pass1234')
        student.save()
        StudentProfile.objects.get_or_create(user=student)

        course, _ = Course.objects.get_or_create(
            title='Intro to Python Intelligence',
            defaults={'description': 'Adaptive python fundamentals course', 'teacher': teacher},
            teacher=teacher,
        )

        loops, _ = ConceptNode.objects.get_or_create(course=course, name='Loops')
        matrix, _ = ConceptNode.objects.get_or_create(course=course, name='Matrix Basics', prerequisite=loops)

        module1, _ = Module.objects.get_or_create(course=course, concept=loops, order=1, title='Loop Essentials')
        Module.objects.get_or_create(course=course, concept=matrix, order=2, title='Matrix Foundations')

        quiz, _ = Quiz.objects.get_or_create(module=module1, defaults={'pass_score': 50})
        if not quiz.questions.exists():
            q = Question.objects.create(quiz=quiz, text='Which loop runs until condition false?', topic_tag='Loops')
            Choice.objects.create(question=q, text='while loop', is_correct=True)
            Choice.objects.create(question=q, text='if statement', is_correct=False)

        self.stdout.write(self.style.SUCCESS('Demo data created. Login: student1/pass1234 or teacher1/pass1234'))
