from django.urls import path

from .views import (
    LeaderboardView,
    PerformanceView
)


urlpatterns = [

    path(
        "",
        LeaderboardView.as_view(),
        name="leaderboard"
    ),

    path(
        "performance/",
        PerformanceView.as_view(),
        name="performance"
    ),
]