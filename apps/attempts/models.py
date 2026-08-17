from django.conf import settings
from django.db import models
from apps.quizzes.models import Quiz, Question, Option


class QuizAttempt(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="attempts"
    )

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="attempts"
    )

    score = models.FloatField(
        default=0
    )

    correct_answers = models.PositiveIntegerField(
        default=0
    )

    wrong_answers = models.PositiveIntegerField(
        default=0
    )

    unanswered = models.PositiveIntegerField(
        default=0
    )

    total_questions = models.PositiveIntegerField(
        default=0
    )

    percentage = models.FloatField(
        default=0
    )

    certificate_eligible = models.BooleanField(
        default=False
    )

    started_at = models.DateTimeField(
        null= True,
        blank = True,
        auto_now_add=True
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):

        return (
            f"{self.user.username} - "
            f"{self.quiz.title}"
        )


class Answer(models.Model):

    attempt = models.ForeignKey(
        QuizAttempt,
        on_delete=models.CASCADE,
        related_name="answers"
    )

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE
    )

    selected_option = models.ForeignKey(
        Option,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    is_correct = models.BooleanField(
        default=False
    )

    marks_obtained = models.FloatField(
        default=0
    )

    def __str__(self):

        return (
            f"{self.attempt.user.username} - "
            f"{self.question.id}"
        )