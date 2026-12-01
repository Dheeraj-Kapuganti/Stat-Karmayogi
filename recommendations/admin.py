
from django.contrib import admin
from .models import StudyPlan, StudyPlanTask


class StudyPlanTaskInline(admin.TabularInline):
    model = StudyPlanTask
    extra = 0


@admin.register(StudyPlan)
class StudyPlanAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'duration_days', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'user__username')
    inlines = [StudyPlanTaskInline]


@admin.register(StudyPlanTask)
class StudyPlanTaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'plan', 'day_number', 'is_completed')
    list_filter = ('is_completed',)
