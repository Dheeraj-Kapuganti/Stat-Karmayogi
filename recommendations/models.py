
from django.db import models
from django.conf import settings


class StudyPlan(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='study_plans'
    )
    title = models.CharField(max_length=200)
    summary = models.TextField()
    duration_days = models.PositiveIntegerField(default=7)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.user.username} - {self.title}'

    @property
    def total_tasks(self):
        return self.tasks.count()

    @property
    def completed_tasks(self):
        return self.tasks.filter(is_completed=True).count()

    @property
    def progress(self):
        total = self.total_tasks
        if not total:
            return 0
        return round(self.completed_tasks / total * 100)


class StudyPlanTask(models.Model):
    plan = models.ForeignKey(
        StudyPlan,
        on_delete=models.CASCADE,
        related_name='tasks'
    )
    day_number = models.PositiveIntegerField()
    title = models.CharField(max_length=200)
    objective = models.TextField()
    activities = models.JSONField(default=list)
    is_completed = models.BooleanField(default=False)

    class Meta:
        ordering = ['day_number']
        constraints = [
            models.UniqueConstraint(
                fields=['plan', 'day_number'],
                name='unique_study_plan_day'
            )
        ]

    def __str__(self):
        return f'Day {self.day_number}: {self.title}'
