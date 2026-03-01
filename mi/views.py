from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def captain(request):
    return HttpResponse('<h1> Hardik Pandya is Captain of mi</h1>')

def vicecaptain(request):
    return HttpResponse('<h2> Surya Kumar Yadav is Vice Captain of mi</h2>')