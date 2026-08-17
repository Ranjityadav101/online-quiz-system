import random

from django.utils import timezone

from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.quizzes.models import Quiz, Question, Option

from .models import QuizAttempt, Answer
from .serializers import (
    QuizAttemptSerializer,
    SubmitQuizSerializer
)


class QuizAttemptViewSet(viewsets.ReadOnlyModelViewSet):

    serializer_class = QuizAttemptSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        user = self.request.user

        if user.role == "ADMIN":

            return QuizAttempt.objects.all().select_related(
                "user",
                "quiz"
            )

        return QuizAttempt.objects.filter(
            user=user
        ).select_related(
            "quiz"
        )

    @action(
        detail=False,
        methods=["post"],
        url_path="submit"
    )
    def submit_quiz(self, request):

        serializer = SubmitQuizSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        quiz_id = serializer.validated_data[
            "quiz_id"
        ]

        submitted_answers = serializer.validated_data[
            "answers"
        ]

        try:

            quiz = Quiz.objects.get(
                id=quiz_id,
                is_published=True
            )

        except Quiz.DoesNotExist:

            return Response(
                {
                    "error": "Quiz not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        # Prevent duplicate attempt if required
        existing = QuizAttempt.objects.filter(
            user=request.user,
            quiz=quiz
        ).exists()

        if existing:

            return Response(
                {
                    "error": "You have already attempted this quiz."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        questions = list(
            quiz.questions.all()
        )

        if quiz.random_questions:

            random.shuffle(questions)

        total_questions = len(questions)

        if total_questions == 0:

            return Response(
                {
                    "error": "This quiz has no questions."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        attempt = QuizAttempt.objects.create(
            user=request.user,
            quiz=quiz,
            total_questions=total_questions
        )

        submitted_dict = {
            item["question_id"]: item.get(
                "option_id"
            )
            for item in submitted_answers
        }

        score = 0
        correct = 0
        wrong = 0
        unanswered = 0

        for question in questions:

            option_id = submitted_dict.get(
                question.id
            )

            selected_option = None

            if option_id:

                try:

                    selected_option = Option.objects.get(
                        id=option_id,
                        question=question
                    )

                except Option.DoesNotExist:

                    attempt.delete()

                    return Response(
                        {
                            "error": (
                                f"Invalid option for "
                                f"question {question.id}."
                            )
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )

            if selected_option is None:

                unanswered += 1

                Answer.objects.create(
                    attempt=attempt,
                    question=question,
                    selected_option=None,
                    is_correct=False,
                    marks_obtained=0
                )

                continue

            if selected_option.is_correct:

                correct += 1

                marks = quiz.marks_per_question

                score += marks

                Answer.objects.create(
                    attempt=attempt,
                    question=question,
                    selected_option=selected_option,
                    is_correct=True,
                    marks_obtained=marks
                )

            else:

                wrong += 1

                marks = -quiz.negative_marking

                score += marks

                Answer.objects.create(
                    attempt=attempt,
                    question=question,
                    selected_option=selected_option,
                    is_correct=False,
                    marks_obtained=marks
                )

        max_score = (
            total_questions *
            quiz.marks_per_question
        )

        percentage = 0

        if max_score > 0:

            percentage = (
                score / max_score
            ) * 100

        percentage = max(
            0,
            round(percentage, 2)
        )

        attempt.score = round(
            score,
            2
        )

        attempt.correct_answers = correct
        attempt.wrong_answers = wrong
        attempt.unanswered = unanswered

        attempt.percentage = percentage

        attempt.certificate_eligible = (
            percentage >= quiz.certificate_percentage
        )

        attempt.completed_at = timezone.now()

        attempt.save()

        return Response(
            QuizAttemptSerializer(
                attempt
            ).data,
            status=status.HTTP_201_CREATED
        )

    @action(
        detail=False,
        methods=["get"],
        url_path="my-results"
    )
    def my_results(self, request):

        attempts = QuizAttempt.objects.filter(
            user=request.user
        ).order_by(
            "-completed_at"
        )

        serializer = QuizAttemptSerializer(
            attempts,
            many=True
        )

        return Response(
            serializer.data
        )