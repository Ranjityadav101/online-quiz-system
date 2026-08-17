from rest_framework import serializers

from apps.attempts.models import QuizAttempt


class LeaderboardSerializer(serializers.ModelSerializer):

    username = serializers.CharField(
        source="user.username"
    )

    quiz_title = serializers.CharField(
        source="quiz.title"
    )

    class Meta:

        model = QuizAttempt

        fields = [
            "id",
            "username",
            "quiz_title",
            "score",
            "percentage",
            "correct_answers",
            "wrong_answers",
            "completed_at"
        ]