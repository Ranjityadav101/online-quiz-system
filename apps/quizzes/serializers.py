from rest_framework import serializers

from .models import Quiz, Question, Option


class OptionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Option
        fields = [
            "id",
            "text",
            "is_correct"
        ]

        extra_kwargs = {
            "is_correct": {
                "write_only": True
            }
        }


class QuestionSerializer(serializers.ModelSerializer):

    options = OptionSerializer(
        many=True
    )

    class Meta:
        model = Question

        fields = [
            "id",
            "quiz",
            "text",
            "order",
            "options"
        ]

        read_only_fields = [
            "quiz"
        ]

    def create(self, validated_data):

        options_data = validated_data.pop(
            "options"
        )

        question = Question.objects.create(
            **validated_data
        )

        for option_data in options_data:

            Option.objects.create(
                question=question,
                **option_data
            )

        return question

    def update(self, instance, validated_data):

        options_data = validated_data.pop(
            "options",
            None
        )

        instance.text = validated_data.get(
            "text",
            instance.text
        )

        instance.order = validated_data.get(
            "order",
            instance.order
        )

        instance.save()

        if options_data is not None:

            instance.options.all().delete()

            for option_data in options_data:

                Option.objects.create(
                    question=instance,
                    **option_data
                )

        return instance


class QuizListSerializer(serializers.ModelSerializer):

    question_count = serializers.IntegerField(
        source="questions.count",
        read_only=True
    )

    class Meta:
        model = Quiz

        fields = [
            "id",
            "title",
            "description",
            "duration_minutes",
            "marks_per_question",
            "negative_marking",
            "random_questions",
            "certificate_percentage",
            "is_published",
            "question_count",
            "created_at"
        ]


class QuizSerializer(serializers.ModelSerializer):

    questions = QuestionSerializer(
        many=True,
        read_only=True
    )

    created_by_name = serializers.CharField(
        source="created_by.username",
        read_only=True
    )

    class Meta:
        model = Quiz

        fields = [
            "id",
            "title",
            "description",
            "duration_minutes",
            "marks_per_question",
            "negative_marking",
            "random_questions",
            "certificate_percentage",
            "is_published",
            "created_by",
            "created_by_name",
            "questions",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "created_by"
        ]