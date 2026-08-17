from django.utils import timezone
from rest_framework import serializers

from apps.quizzes.models import Quiz, Question, Option

from .models import QuizAttempt, Answer


class AnswerSubmitSerializer(serializers.Serializer):

    question_id = serializers.IntegerField()

    option_id = serializers.IntegerField(
        allow_null=True,
        required=False
    )


class SubmitQuizSerializer(serializers.Serializer):

    quiz_id = serializers.IntegerField()

    answers = AnswerSubmitSerializer(
        many=True
    )


class AnswerSerializer(serializers.ModelSerializer):

    question_text = serializers.CharField(
        source="question.text",
        read_only=True
    )

    selected_option_text = serializers.CharField(
        source="selected_option.text",
        read_only=True
    )

    class Meta:

        model = Answer

        fields = [
            "id",
            "question",
            "question_text",
            "selected_option",
            "selected_option_text",
            "is_correct",
            "marks_obtained"
        ]


class QuizAttemptSerializer(serializers.ModelSerializer):

    quiz_title = serializers.CharField(
        source="quiz.title",
        read_only=True
    )

    username = serializers.CharField(
        source="user.username",
        read_only=True
    )

    answers = AnswerSerializer(
        many=True,
        read_only=True
    )

    class Meta:

        model = QuizAttempt

        fields = [
            "id",
            "user",
            "username",
            "quiz",
            "quiz_title",
            "score",
            "correct_answers",
            "wrong_answers",
            "unanswered",
            "total_questions",
            "percentage",
            "certificate_eligible",
            "started_at",
            "completed_at",
            "answers"
        ]

        read_only_fields = fields