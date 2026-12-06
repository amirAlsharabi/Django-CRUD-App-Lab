from django.db import models
from django.contrib.auth.models import User


class Workout(models.Model):
    title = models.CharField(max_length=100)
    date = models.DateField()
    duration_minutes = models.PositiveIntegerField()
    is_completed = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='workouts')

    class Meta:
        db_table = 'workouts'
        ordering = ['-date']

    def __str__(self):
        return self.title


class Exercise(models.Model):
    name = models.CharField(max_length=100)
    sets = models.PositiveIntegerField()
    reps = models.PositiveIntegerField()
    weight_kg = models.PositiveIntegerField(null=True, blank=True)
    workout = models.ForeignKey(Workout, on_delete=models.CASCADE, related_name='exercises')

    class Meta:
        db_table = 'exercises'

    def __str__(self):
        return f"{self.name} ({self.sets}x{self.reps})"