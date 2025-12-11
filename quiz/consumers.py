import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.utils import timezone
from .models import Question, BuzzerEvent

class BuzzerConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.quiz_id = self.scope['url_route']['kwargs']['quiz_id']
        self.group_name = f"quiz_{self.quiz_id}"
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        question_id = data.get("question_id")
        user = self.scope["user"]

        # Record buzzer event only if one hasn't been recorded yet for this question.
        if not await self.has_buzzer_event(question_id):
            await self.create_buzzer_event(question_id, user.username)
            message = f"{user.username} buzzed in first!"
            await self.channel_layer.group_send(
                self.group_name,
                {
                    "type": "buzzer_message",
                    "message": message,
                }
            )
        else:
            await self.send(text_data=json.dumps({"message": "Buzzer already pressed"}))

    async def buzzer_message(self, event):
        message = event["message"]
        await self.send(text_data=json.dumps({"message": message}))

    @database_sync_to_async
    def has_buzzer_event(self, question_id):
        return BuzzerEvent.objects.filter(question_id=question_id).exists()

    @database_sync_to_async
    def create_buzzer_event(self, question_id, username):
        # For simplicity, we assume a user object exists for the given username.
        # In a real application, use self.scope['user'] directly.
        from django.contrib.auth.models import User
        question = Question.objects.get(id=question_id)
        user = User.objects.get(username=username)
        return BuzzerEvent.objects.create(question=question, user=user, timestamp=timezone.now())
