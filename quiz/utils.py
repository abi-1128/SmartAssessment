from django.utils.timezone import now
from datetime import timedelta

def is_buzzer_pressed_recently(user, question):
    """
    Checks if the user has pressed the buzzer for the question within the last few seconds.
    This helps in preventing multiple rapid buzzer presses.
    """
    from .models import Buzzer
    recent_buzzer = Buzzer.objects.filter(user=user, question=question).order_by('-time_pressed').first()
    if recent_buzzer and (now() - recent_buzzer.time_pressed) < timedelta(seconds=2):
        return True
    return False
