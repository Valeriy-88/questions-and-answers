from django.urls import path

from .views import (
    AnswerDetailView,
    AnswersView,
    QuestionDetailView,
    QuestionView,
)

app_name = "mytask"

urlpatterns = [
    path("questions/", QuestionView.as_view(), name="questions"),
    path("questions/<int:id>", QuestionDetailView.as_view(), name="questions_id"),
    path("questions/<int:id>/answers/", AnswersView.as_view(), name="answers"),
    path("answers/<int:id>", AnswerDetailView.as_view(), name="answers_id"),
]
