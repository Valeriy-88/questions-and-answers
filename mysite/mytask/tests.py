from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Answer, Question


class QuestionTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.question = Question.objects.create(text="hello test task")

    def test_get_question_id(self):
        response = self.client.get(
            reverse("mytask:questions_id", kwargs={"id": self.question.pk})
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_question(self):
        response = self.client.post(
            reverse("mytask:questions"),
            {"text": "new question"},
            format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Question.objects.filter(text="new question").exists())

    def test_get_list_questions(self):
        response = self.client.get(reverse("mytask:questions"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_question(self):
        response = self.client.delete(
            reverse("mytask:questions_id", kwargs={"id": self.question.pk}),
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class AnswerTest(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.question = Question.objects.create(text="hello test task")
        cls.answer = Answer.objects.create(
            text="my answer for question", question_id=cls.question
        )

    def test_get_answer_id(self):
        response = self.client.get(
            reverse(
                "mytask:answers_id",
                kwargs={"id": self.answer.pk}
            )
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_answer(self):
        response = self.client.post(
            reverse(
                "mytask:answers",
                kwargs={"id": self.question.pk}
            ),
            {
                "text": "new answer for question",
                "question_id": self.question.pk
            },
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(
            Answer.objects.filter(
                text="new answer for question"
            ).exists()
        )

    def test_delete_answer(self):
        response = self.client.delete(
            reverse("mytask:answers_id", kwargs={"id": self.answer.pk}),
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
