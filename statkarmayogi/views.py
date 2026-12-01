from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q

from accounts.models import User
from learning.models import LearningMaterial, Subject, Topic
from assessment.models import Assessment, Question, AssessmentAttempt, AttemptAnswer
from recommendations.models import StudyPlan


@login_required
def home(request):

    if request.user.role == 'admin':
        context = {
            'is_admin': True,
            'total_learners': User.objects.filter(role='learner').count(),
            'total_subjects': Subject.objects.count(),
            'total_topics': Topic.objects.count(),
            'total_assessments': Assessment.objects.count(),
            'total_questions': Question.objects.count(),
            'pending_questions': Question.objects.filter(
                source='ai',
                is_approved=False
            ).count(),
            'total_materials': LearningMaterial.objects.count(),

            'recent_learners': User.objects.filter(
                role='learner'
            ).order_by('-date_joined')[:5],

            'recent_assessments': Assessment.objects.select_related(
                'subject', 'user'
            ).order_by('-created_at')[:5],
        }

    else:
        total_materials = LearningMaterial.objects.filter(
            user=request.user
        ).count()

        total_assessments = AssessmentAttempt.objects.filter(
            user=request.user,
            submitted_at__isnull=False
        ).count()

        performance = AttemptAnswer.objects.filter(
            attempt__user=request.user,
            attempt__submitted_at__isnull=False
        ).aggregate(
            total=Count('id'),
            correct=Count('id', filter=Q(is_correct=True))
        )

        total_answers = performance['total']
        correct_answers = performance['correct']

        if total_answers == 0:
            overall_percentage = 0
            competency_level = 'Not Assessed'
        else:
            overall_percentage = round(
                (correct_answers / total_answers) * 100
            )

            if overall_percentage < 60:
                competency_level = 'High Gap'
            elif overall_percentage <= 80:
                competency_level = 'Moderate Gap'
            else:
                competency_level = 'Proficient'

        context = {
            'is_admin': False,
            'total_materials': total_materials,
            'total_assessments': total_assessments,
            'competency_level': competency_level,
            'overall_percentage': overall_percentage,
            'total_study_plans': StudyPlan.objects.filter(
                user=request.user
            ).count(),

            'recent_activity': AssessmentAttempt.objects.filter(
                user=request.user,
                submitted_at__isnull=False
            ).select_related(
                'assessment'
            ).order_by('-submitted_at')[:5],
        }

    return render(request, 'home.html', context)