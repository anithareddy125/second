from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h1> Virat Kohli is the captain of RCB<h1>')

def vicecaptain(request):
    return HttpResponse('<h2>Rajat Patidar is vice captain of rcb')
