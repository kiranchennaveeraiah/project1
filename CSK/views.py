from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>M S Dhoni is A Captain Cool</h1>')

def ViceCaptain(request):
    return HttpResponse('<h1>Suresh Raina is a Vice Captain</h1>')