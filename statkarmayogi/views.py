
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from learning.models import LearningMaterial


@login_required
def home(request):
    context = {
        'total_materials': LearningMaterial.objects.filter(
            user=request.user
        ).count(),
        'total_assessments': 0,
        'competency_level': 'Not Assessed',
        'total_study_plans': 0,
    }

    return render(request, 'home.html', context)
