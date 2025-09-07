import uuid
from typing import TYPE_CHECKING, Optional

from django.db import models
from django.db.models.manager import Manager

if TYPE_CHECKING:
    from django.db.models.manager import Manager


class Question(models.Model):
    class Meta:
        verbose_name: str = "Вопрос"
        verbose_name_plural: str = "Вопросы"

    text: models.TextField = models.TextField(
        verbose_name="текст вопроса",
        blank=True,
        null=True,
    )
    created_at: models.DateTimeField = models.DateTimeField(
        verbose_name="Дата вопроса", auto_now_add=True
    )

    if TYPE_CHECKING:
        answers: Manager["Answer"]
    else:
        answers: models.Manager

    def __str__(self) -> str:
        return f"{self.text[:100] if self.text else 'No text'} - {self.created_at}"

    @classmethod
    def create_question(cls, text: Optional[str] = None) -> "Question":
        """Создание вопроса с опциональным текстом"""
        return cls.objects.create(text=text)


class Answer(models.Model):
    class Meta:
        verbose_name: str = "Ответ"
        verbose_name_plural: str = "Ответы"

    question_id: models.ForeignKey = models.ForeignKey(
        Question,
        verbose_name="вопрос",
        on_delete=models.CASCADE,
        related_name="answers",
    )
    user_id: models.UUIDField = models.UUIDField(
        default=uuid.uuid4, editable=False,
        unique=True, verbose_name="ID пользователя"
    )
    text: models.TextField = models.TextField(
        verbose_name="текст ответа",
        blank=True,
        null=True,
    )
    created_at: models.DateTimeField = models.DateTimeField(
        verbose_name="Дата ответа", auto_now_add=True
    )

    if TYPE_CHECKING:
        question: Question
    else:
        question: models.Manager

    def __str__(self) -> str:
        question_text = (
            str(self.question_id)[:30] + "..."
            if len(str(self.question_id)) > 30
            else str(self.question_id)
        )
        answer_text = (
            (self.text or "")[:30] + "..."
            if len(self.text or "") > 30
            else (self.text or "No text")
        )
        return f"Вопрос: {question_text} | Ответ: {answer_text}"

    @classmethod
    def create_answer(
        cls,
        question: Question,
        text: Optional[str] = None,
        user_id: Optional[uuid.UUID] = None,
    ) -> "Answer":
        """Создание ответа на вопрос"""
        return cls.objects.create(
            question_id=question, text=text, user_id=user_id or uuid.uuid4()
        )
