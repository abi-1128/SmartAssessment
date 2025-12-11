from django.urls import re_path
from . import consumers

websocket_urlpatterns = [
    # WebSocket for buzzer events. Expects a quiz id in the URL.
    re_path(r'ws/quiz/(?P<quiz_id>\d+)/$', consumers.BuzzerConsumer.as_asgi()),
]
