import re
import uuid
from datetime import datetime
from typing import List, Optional, Any

from pydantic import BaseModel, Field, field_validator


class QuestionCreateRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=5,
        max_length=2000,
        description="Текст вопроса"
    )

    @field_validator("text")
    def validate_text_content(cls, v):
        """Валидация содержания текста вопроса"""
        v = v.strip()

        if len(v) < 5:
            raise ValueError("Текст вопроса должен быть не менее 5 символов")

        words = v.split()
        if len(words) <= 2:
            raise ValueError("Вопрос должен содержать хотя бы 2 слова")

        if re.search(r"<[^>]+>", v):
            raise ValueError("HTML теги запрещены в тексте вопроса")

        if re.search(r'[!@#$%^&*()_+={}\[\]:;"\'<>,.?/\\|~`]{5,}', v):
            raise ValueError("Слишком много специальных символов")

        return v


class QuestionResponse(BaseModel):
    id: int
    text: str
    created_at: datetime
    message: Optional[str] = None

    class Config:
        from_attributes = True


class AnswerCreateRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=5,
        max_length=5000,
        description="Текст ответа"
    )

    @field_validator("text")
    def validate_answer_text(cls, v):
        """Валидация текста ответа"""
        v = v.strip()

        if len(v) < 1:
            raise ValueError("Ответ не может быть пустым")

        if len(v) < 5 and not any(char.isalpha() for char in v):
            raise ValueError("Ответ слишком короткий или не содержит текста")

        if re.search(r"(.)\1{5,}", v):
            raise ValueError("Текст содержит подозрительные повторения")

        return v


class AnswerResponse(BaseModel):
    id: int
    text: str
    question_id: int
    user_id: uuid.UUID
    created_at: datetime
    message: Optional[str] = None

    class Config:
        from_attributes = True


class AnswerDetailResponse(BaseModel):
    id: int
    text: str
    question_id: int
    user_id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True


class QuestionDetailResponse(BaseModel):
    id: int
    text: str
    created_at: datetime
    answers: List[dict[str, Any]] = []

    class Config:
        from_attributes = True


class QuestionListResponse(BaseModel):
    id: int
    text: str
    created_at: datetime

    class Config:
        from_attributes = True


class ErrorResponse(BaseModel):
    error: str
    details: Optional[List[dict]] = None


class MessageResponse(BaseModel):
    message: str
