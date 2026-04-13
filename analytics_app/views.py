from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.shortcuts import render

from courses.models import QuestionResponse


@login_required
def weakness_heatmap(request):
    rows = (
        QuestionResponse.objects.filter(attempt__student=request.user)
        .values('question__topic_tag')
        .annotate(avg_correct=Avg('selected_choice__is_correct'))
    )

    labels = []
    strengths = []
    for row in rows:
        labels.append(row['question__topic_tag'])
        strengths.append(round((row['avg_correct'] or 0) * 100, 2))

    context = {
        'labels': labels,
        'strengths': strengths,
    }
    return render(request, 'dashboard/heatmap.html', context)
