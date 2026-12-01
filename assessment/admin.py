
from django.contrib import admin
from .models import (
    Assessment,
    Question,
    AssessmentAttempt,
    AttemptAnswer
)

admin.site.register(Assessment)
admin.site.register(Question)
admin.site.register(AssessmentAttempt)
admin.site.register(AttemptAnswer)
