from django.shortcuts import render
import datetime
from django.http import HttpResponse



# Create your views here.

def index(request):
  return render(request, "hello/index.html")

def greet(request, name):
  return render(request, "hello/greet.html", {"name": name.capitalize()})

def newyear(request):
  now = datetime.datetime.now()
  return render(
      request,
      "newyear/index.html",
      {"newyear": now.month == 1 and now.day == 1},
  )