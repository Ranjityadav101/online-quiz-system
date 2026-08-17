from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from apps.common.permissions import IsAdminRole

from .models import Quiz, Question, Option
from .serializers import (
    QuizSerializer,
    QuizListSerializer,
    QuestionSerializer,
    OptionSerializer
)


class QuizViewSet(viewsets.ModelViewSet):

    queryset = Quiz.objects.all().prefetch_related(
        "questions__options"
    )

    permission_classes = [
        IsAuthenticated
    ]

    def get_serializer_class(self):

        if self.action == "list":
            return QuizListSerializer

        return QuizSerializer

    def get_queryset(self):

        user = self.request.user

        if user.role == "ADMIN":
            return self.queryset

        return self.queryset.filter(
            is_published=True
        )

    def perform_create(self, serializer):

        serializer.save(
            created_by=self.request.user
        )

    def get_permissions(self):

        if self.action in [
            "create",
            "update",
            "partial_update",
            "destroy"
        ]:

            return [IsAdminRole()]

        return [IsAuthenticated()]


class QuestionViewSet(viewsets.ModelViewSet):

    queryset = Question.objects.all().prefetch_related(
        "options"
    )

    serializer_class = QuestionSerializer

    permission_classes = [
        IsAdminRole
    ]


class OptionViewSet(viewsets.ModelViewSet):

    queryset = Option.objects.all()

    serializer_class = OptionSerializer

    permission_classes = [
        IsAdminRole
    ]