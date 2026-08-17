from rest_framework.routers import DefaultRouter

from .views import QuizAttemptViewSet


router = DefaultRouter()

router.register(
    "attempts",
    QuizAttemptViewSet,
    basename="attempt"
)

urlpatterns = router.urls