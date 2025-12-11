from django.urls import path
from .views import quiz_view, buzzer_pressed

urlpatterns = [
    path('quiz/<int:quiz_id>/', quiz_view, name='quiz_view'),
    path('buzzer/', buzzer_pressed, name='buzzer_pressed'),
]
