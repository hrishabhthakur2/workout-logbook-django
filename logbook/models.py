from django.db import models

class Workout(models.Model):
    workout_name = models.CharField(max_length=100)
    date = models.DateField(auto_now_add=True)


class Set(models.Model):
    workout = models.ForeignKey(
        Workout,
        on_delete=models.CASCADE,
        related_name='sets'
    )

    exercise = models.CharField(max_length=100)
    weight = models.FloatField()
    reps = models.IntegerField()
    rir = models.IntegerField()

    def __str__(self):
        return f"{self.workout.workout_name} - {self.exercise}"