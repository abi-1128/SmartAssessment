from django.shortcuts import render, get_object_or_404
from .models import *
from django.utils.timezone import now
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
import json
from .utils import is_buzzer_pressed_recently


# Views
def quiz_view(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.question_set.all()
    return render(request, 'quiz.html', {'quiz': quiz, 'questions': questions})

def buzzer_pressed(request):
    if request.method == "POST":
        data = json.loads(request.body)
        question_id = data.get('question_id')
        question = get_object_or_404(Question, id=question_id)
        buzzer, created = Buzzer.objects.get_or_create(user=request.user, question=question)
        return JsonResponse({'message': 'Buzzer pressed', 'time': buzzer.time_pressed.isoformat()})
    return JsonResponse({'error': 'Invalid request'}, status=400)




def buzzer_pressed(request):
    if request.method == "POST":
        data = json.loads(request.body)
        question_id = data.get('question_id')
        question = get_object_or_404(Question, id=question_id)

        if is_buzzer_pressed_recently(request.user, question):
            return JsonResponse({'error': 'Buzzer already pressed recently'}, status=400)

        buzzer, created = Buzzer.objects.get_or_create(user=request.user, question=question)
        return JsonResponse({'message': 'Buzzer pressed', 'time': buzzer.time_pressed.isoformat()})

    return JsonResponse({'error': 'Invalid request'}, status=400)
