from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from apps.accounts.models import User
from apps.quizzes.models import Quiz, Question, Option


# Create your tests here.

class QuizFlowTest(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_user(username="admin", password="admin123", is_admin=True)
        self.user = User.objects.create_user(username="user", password="user123")
        self.quiz = Quiz.objects.create(title="Python Basics", created_by=self.admin)
        self.question = Question.objects.create(quiz=self.quiz, text="What is Python?")
        self.option = Option.objects.create(question=self.question, text="Programming Language", is_correct=True)

    def test_quiz_submission(self):
        self.client.login(username="user", password="user123")
        url = reverse("quiz-submit", args=[self.quiz.id])
        data = {"answers": {self.question.id: self.option.id}}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, 201)

