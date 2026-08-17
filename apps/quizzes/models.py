from django.conf import settings
from django.db import models


class Quiz(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField(
        blank=True
    )

    duration_minutes = models.PositiveIntegerField(
        default=30
    )

    marks_per_question = models.FloatField(
        default=1
    )

    negative_marking = models.FloatField(
        default=0
    )

    random_questions = models.BooleanField(
        default=False
    )

    certificate_percentage = models.FloatField(
        default=60
    )

    is_published = models.BooleanField(
        default=False
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="created_quizzes"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title


class Question(models.Model):

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    text = models.TextField()

    order = models.PositiveIntegerField(
        default=1
    )

    def __str__(self):
        return self.text[:50]


class Option(models.Model):

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="options"
    )

    text = models.CharField(
        max_length=500
    )

    is_correct = models.BooleanField(
        default=False
    )

    def __str__(self):
        return self.text