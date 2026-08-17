from django.db.models import Avg, Max
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from apps.attempts.models import QuizAttempt
from .serializers import LeaderboardSerializer


class LeaderboardView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        quiz_id = request.query_params.get(
            "quiz"
        )

        attempts = QuizAttempt.objects.filter(
            completed_at__isnull=False
        )

        if quiz_id:

            attempts = attempts.filter(
                quiz_id=quiz_id
            )

        attempts = attempts.select_related(
            "user",
            "quiz"
        ).order_by(
            "-score",
            "-percentage",
            "completed_at"
        )[:100]

        serializer = LeaderboardSerializer(
            attempts,
            many=True
        )

        return Response(
            serializer.data
        )


class PerformanceView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        attempts = QuizAttempt.objects.filter(
            user=request.user
        )

        total_attempts = attempts.count()

        average_score = attempts.aggregate(
            Avg("score")
        )["score__avg"] or 0

        highest_score = attempts.aggregate(
            Max("score")
        )["score__max"] or 0

        average_percentage = attempts.aggregate(
            Avg("percentage")
        )["percentage__avg"] or 0

        total_correct = sum(
            attempt.correct_answers
            for attempt in attempts
        )

        total_wrong = sum(
            attempt.wrong_answers
            for attempt in attempts
        )

        total_unanswered = sum(
            attempt.unanswered
            for attempt in attempts
        )

        return Response({

            "username": request.user.username,

            "total_attempts": total_attempts,

            "average_score": round(
                average_score,
                2
            ),

            "highest_score": round(
                highest_score,
                2
            ),

            "average_percentage": round(
                average_percentage,
                2
            ),

            "total_correct": total_correct,

            "total_wrong": total_wrong,

            "total_unanswered": total_unanswered
        })