from django.contrib import admin

# Register your models here.

from .models import (
    QuizAttempt,
    Answer
)

class AnswerInline(admin.TabularInline):

    model = Answer

    extra = 0

    readonly_fields = (
        "question",
        "selected_option",
        "is_correct",
        "marks_obtained"
    )

@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "quiz",
        "score",
        "percentage",
        "correct_answers",
        "wrong_answers",
        "certificate_eligible",
        "completed_at"
    )

    list_filter = (
        "quiz",
        "certificate_eligible"
    )

    search_fields = (
        "user__username",
        "quiz__title"
    )

    inlines = [
        AnswerInline
    ]


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):

    list_display = (
        "attempt",
        "question",
        "selected_option",
        "is_correct",
        "marks_obtained"
    )
