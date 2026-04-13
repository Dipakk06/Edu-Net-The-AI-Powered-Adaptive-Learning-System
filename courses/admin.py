from django.contrib import admin

from .models import Choice, ConceptNode, Course, Module, Question, Quiz

admin.site.register(Course)
admin.site.register(Module)
admin.site.register(ConceptNode)
admin.site.register(Quiz)
admin.site.register(Question)
admin.site.register(Choice)
