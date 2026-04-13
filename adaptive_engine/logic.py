from courses.models import StudentConceptMastery


def concept_score(student, concept):
    mastery = StudentConceptMastery.objects.filter(student=student, concept=concept).first()
    return mastery.score if mastery else 0


def concept_unlocked(student, concept):
    if not concept.prerequisite:
        return True
    return concept_score(student, concept.prerequisite) >= 50


def adaptive_message(student, concept):
    if not concept.prerequisite:
        return 'Start learning this concept now.'

    pre_score = concept_score(student, concept.prerequisite)
    if pre_score < 50:
        return f"Locked: review prerequisite '{concept.prerequisite.name}'."
    if pre_score > 90:
        return f"Fast Track enabled: you can skip intro for '{concept.name}'."
    return 'Unlocked: continue with normal pace.'
