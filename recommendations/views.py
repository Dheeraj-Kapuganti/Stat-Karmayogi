
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.http import require_POST
from django.db.models import Count, Q

from assessment.models import AttemptAnswer
from .models import StudyPlan, StudyPlanTask
from .services import generate_study_plan
from django.db import transaction

def is_learner(user):
    return user.is_authenticated and user.role == 'learner'


@login_required
@user_passes_test(is_learner)
def study_plan(request):

    plan = StudyPlan.objects.filter(
        user=request.user,
        is_active=True
    ).prefetch_related('tasks').first()

    return render(request, 'recommendations/study_plan.html', {
        'plan': plan
    })


@login_required
@user_passes_test(is_learner)
@require_POST
def generate_plan(request):

    topic_stats = AttemptAnswer.objects.filter(
        attempt__user=request.user,
        attempt__submitted_at__isnull=False,
        question__assessment__topic__isnull=False
    ).values(
        'question__assessment__topic__name',
        'question__assessment__subject__name'
    ).annotate(
        total_answered=Count('id'),
        correct_answers=Count('id', filter=Q(is_correct=True))
    )

    topic_data = []

    for item in topic_stats:
        total = item['total_answered']
        correct = item['correct_answers']

        if total == 0:
            continue

        percentage = round((correct / total) * 100, 2)

        if percentage < 60:
            status = 'High Gap'
        elif percentage <= 80:
            status = 'Moderate Gap'
        else:
            status = 'Proficient'

        topic_data.append({
            'topic': item['question__assessment__topic__name'],
            'subject': item['question__assessment__subject__name'],
            'accuracy': percentage,
            'status': status
        })

    if not topic_data:
        messages.error(
            request,
            'Complete an assessment with an assigned topic before generating a study plan.'
        )
        return redirect('study_plan')

    try:
        data = generate_study_plan(topic_data)

        with transaction.atomic():
            StudyPlan.objects.filter(
                user=request.user,
                is_active=True
            ).update(is_active=False)

            plan = StudyPlan.objects.create(
                user=request.user,
                title=data['title'],
                summary=data['summary'],
                duration_days=7
            )

            StudyPlanTask.objects.bulk_create([
                StudyPlanTask(
                    plan=plan,
                    day_number=day['day'],
                    title=day['title'],
                    objective=day['objective'],
                    activities=day['activities']
                )
                for day in data['days']
            ])

        messages.success(request, 'Your personalized study plan has been generated.')

    except Exception as error:
        messages.error(request, f'Could not generate study plan: {error}')

    return redirect('study_plan')


@login_required
@user_passes_test(is_learner)
@require_POST
def toggle_task(request, task_id):

    task = get_object_or_404(
        StudyPlanTask,
        id=task_id,
        plan__user=request.user,
        plan__is_active=True
    )

    task.is_completed = not task.is_completed
    task.save(update_fields=['is_completed'])

    messages.success(
        request,
        'Task status updated.'
    )

    return redirect('study_plan')
