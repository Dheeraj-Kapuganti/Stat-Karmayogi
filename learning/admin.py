from django.contrib import admin
from .models import LearningMaterial, Subject, Topic

admin.site.register(LearningMaterial)
admin.site.register(Subject)
admin.site.register(Topic)