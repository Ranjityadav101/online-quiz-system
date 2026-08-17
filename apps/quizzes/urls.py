from rest_framework.routers import DefaultRouter

from .views import (
    QuizViewSet,
    QuestionViewSet,
    OptionViewSet
)

router = DefaultRouter()

router.register(
    "quizzes",
    QuizViewSet,
    basename="quiz"
)

router.register(
    "questions",
    QuestionViewSet,
    basename="question"
)

router.register(
    "options",
    OptionViewSet,
    basename="option"
)

urlpatterns = router.urls