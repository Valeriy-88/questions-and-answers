import uuid

from django.core.management.base import BaseCommand

from mytask.models import Answer, Question


class Command(BaseCommand):
    def handle(self, *args, **options):
        question = Question.create_question("Sample question")

        for i in range(3):
            Answer.create_answer(
                question=question,
                text=f"Sample answer {i + 1}",
                user_id=uuid.uuid4()
            )

        self.stdout.write(self.style.SUCCESS("Successfully created sample data"))
