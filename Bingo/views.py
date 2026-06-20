from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm

# Create your views here.
def HolaMundo(request):
    titulo="Bingo +"
    return render(request, 'inicio.html', {'mytitle':titulo})