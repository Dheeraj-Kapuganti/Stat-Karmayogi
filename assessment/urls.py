
from django.urls import path
from . import views

urlpatterns = [
    # Admin assessment management
    path('create/', views.create_assessment, name='create_assessment'),
    path('list/', views.assessment_list, name='assessment_list'),

    path(
        '<int:assessment_id>/questions/',
        views.question_list,
        name='question_list'
    ),

    path(
        '<int:assessment_id>/questions/add/',
        views.add_question,
        name='add_question'
    ),

    path(
        'questions/<int:question_id>/edit/',
        views.edit_question,
        name='edit_question'
    ),

    path(
        'questions/<int:question_id>/delete/',
        views.delete_question,
        name='delete_question'
    ),

    path(
        '<int:assessment_id>/questions/generate/',
        views.generate_questions,
        name='generate_questions'
    ),

    path(
        'questions/<int:question_id>/approve/',
        views.approve_question,
        name='approve_question'
    ),

    path(
        'questions/<int:question_id>/reject/',
        views.reject_question,
        name='reject_question'
    ),

    # Learner assessment
    path(
        'available/',
        views.learner_assessment_list,
        name='learner_assessment_list'
    ),

    path(
        '<int:assessment_id>/start/',
        views.start_assessment,
        name='start_assessment'
    ),

    path(
        'attempt/<int:attempt_id>/',
        views.take_assessment,
        name='take_assessment'
    ),

    path(
        'attempt/<int:attempt_id>/result/',
        views.assessment_result,
        name='assessment_result'
    ),

    path(
        'my-attempts/',
        views.my_attempts,
        name='my_attempts'
    ),
    path(
    'competency-analysis/',
    views.competency_analysis,
    name='competency_analysis'
),
]
