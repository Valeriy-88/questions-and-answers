import uuid

from django.http import Http404
from django.shortcuts import get_object_or_404
from pydantic import ValidationError
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import (
    Answer,
    Question,
)
from .schemas import (
    AnswerCreateRequest,
    AnswerDetailResponse,
    AnswerResponse,
    ErrorResponse,
    MessageResponse,
    QuestionCreateRequest,
    QuestionDetailResponse,
    QuestionListResponse,
    QuestionResponse,
)


class QuestionView(APIView):
    def get(self, request):
        """GET /questions/ - список всех вопросов"""
        try:
            questions = Question.objects.all()
            response_data = [
                QuestionListResponse.from_orm(question).dict()
                for question in questions
            ]
            return Response(response_data, status=status.HTTP_200_OK)
        except Exception as e:
            error = ErrorResponse(error="Internal server error")
            return Response(
                error.dict(),
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def post(self, request):
        """POST /questions/ - создать новый вопрос"""
        try:
            text_data = request.data.get('text', '')
            if isinstance(text_data, list):
                text_data = text_data[0] if text_data else ''

            question_data = QuestionCreateRequest(text=text_data)
            question = Question.objects.create(text=question_data.text)

            response_data = QuestionResponse(
                id=question.id,
                text=question.text,
                created_at=question.created_at,
                message="Question created successfully",
            )
            return Response(response_data.dict(), status=status.HTTP_201_CREATED)

        except ValidationError as e:
            error = ErrorResponse(error="Validation error", details=e.errors())
            return Response(error.dict(), status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            error = ErrorResponse(error="Internal server error")
            return Response(
                error.dict(),
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class QuestionDetailView(APIView):
    def get(self, request, id: int):
        """GET /questions/{id} - получить вопрос со всеми ответами"""
        try:
            question = get_object_or_404(
                Question.objects.prefetch_related("answers"), id=id
            )
            answers_data = []
            for answer in question.answers.all():
                answer_dict = AnswerDetailResponse(
                    id=answer.id,
                    text=answer.text,
                    question_id=answer.question_id.id,
                    user_id=answer.user_id,
                    created_at=answer.created_at,
                ).dict()
                answers_data.append(answer_dict)

            response_data = QuestionDetailResponse(
                id=id,
                text=question.text,
                created_at=question.created_at,
                answers=answers_data,
            )

            return Response(response_data.dict(), status=status.HTTP_200_OK)

        except Http404:
            error = ErrorResponse(error=f"Question with id {id} not found")
            return Response(error.dict(), status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            error = ErrorResponse(error="Internal server error")
            return Response(
                error.dict(),
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def delete(self, request, id: uuid.UUID):
        """DELETE /questions/{id} - удалить вопрос"""
        try:
            question = get_object_or_404(Question, id=id)
            question.delete()

            response_data = MessageResponse(message="Вопрос успешно удален")
            return Response(response_data.dict(), status=status.HTTP_200_OK)

        except Http404:
            error = ErrorResponse(error=f"Question with id {id} not found")
            return Response(error.dict(), status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            error = ErrorResponse(error="Internal server error")
            return Response(
                error.dict(),
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class AnswersView(APIView):
    def post(self, request, id: int):
        """POST /questions/{id}/answers/ - добавить ответ к вопросу"""
        try:
            question = get_object_or_404(Question, id=id)
            text_data = request.data.get('text', '')
            if isinstance(text_data, list):
                text_data = text_data[0] if text_data else ''
                print(text_data)

            answer_data = AnswerCreateRequest(text=text_data)

            answer = Answer.objects.create(
                text=answer_data.text,
                question_id=question
            )
            response_data = AnswerResponse(
                id=answer.id,
                text=answer.text,
                question_id=id,
                user_id=answer.user_id,
                created_at=answer.created_at,
                message="Answer created successfully",
            )

            return Response(response_data.dict(), status=status.HTTP_201_CREATED)

        except ValidationError as e:
            error = ErrorResponse(error="Validation error", details=e.errors())
            return Response(error.dict(), status=status.HTTP_400_BAD_REQUEST)
        except Http404:
            error = ErrorResponse(error=f"Question with id {id} not found")
            return Response(error.dict(), status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            error = ErrorResponse(error="Internal server error")
            return Response(
                error.dict(),
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class AnswerDetailView(APIView):
    def get(self, request, id: int):
        """GET /answers/{id} - получить ответ по ID"""
        try:
            answer = get_object_or_404(Answer, id=id)

            response_data = AnswerDetailResponse(
                id=answer.id,
                text=answer.text,
                question_id=answer.question_id.id,
                user_id=answer.user_id,
                created_at=answer.created_at,
            )

            return Response(response_data.dict(), status=status.HTTP_200_OK)

        except Http404:
            error = ErrorResponse(error=f"Answer with id {id} not found")
            return Response(error.dict(), status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            error = ErrorResponse(error="Internal server error")
            return Response(
                error.dict(),
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def delete(self, request, id: uuid.UUID):
        """DELETE /answers/{id} - удалить ответ на вопрос"""
        try:
            answer = get_object_or_404(Answer, id=id)
            answer.delete()

            response_data = MessageResponse(message="Ответ успешно удален")
            return Response(response_data.dict(), status=status.HTTP_200_OK)

        except Http404:
            error = ErrorResponse(error=f"Answer with id {id} not found")
            return Response(error.dict(), status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            error = ErrorResponse(error="Internal server error")
            return Response(
                error.dict(),
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
