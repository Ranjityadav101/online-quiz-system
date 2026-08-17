from django.contrib import admin

from .models import (
    Quiz,
    Question,
    Option
)


class OptionInline(admin.TabularInline):

    model = Option

    extra = 4


class QuestionAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "quiz",
        "text",
        "order"
    )

    list_filter = (
        "quiz",
    )

    inlines = [
        OptionInline
    ]


class QuestionInline(admin.TabularInline):

    model = Question

    extra = 0


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "created_by",
        "duration_minutes",
        "is_published",
        "created_at"
    )

    list_filter = (
        "is_published",
        "random_questions"
    )

    search_fields = (
        "title",
        "description"
    )

    inlines = [
        QuestionInline
    ]


admin.site.register(
    Question,
    QuestionAdmin
)

admin.site.register(
    Option
)