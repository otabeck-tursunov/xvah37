from django.shortcuts import render
from .models import Correct, Incorrect


def index_view(request):
    correct = None
    incorrects = None
    message = None

    search = request.GET.get('search')
    if search:
        search = search.lower()
        corrects = Correct.objects.filter(word=search)
        if corrects.exists():
            correct = corrects.first()
            incorrects = correct.incorrect_set.all()
        else:
            incorrects = Incorrect.objects.filter(word=search)
            if incorrects.exists():
                incorrect = incorrects.first()
                correct = incorrect.correct
                incorrects = correct.incorrect_set.all()
            else:
                if 'x' not in search and 'h' not in search:
                    message = "So'z tarkibida h yoki x mavjud emas!"
                else:
                    message = "Afsus! Bunday so'z mavjud emas!"

    context = {
        'correct': correct,
        'incorrects': incorrects,
        'message': message,
        'search': search,
    }
    return render(request, 'index.html', context)
