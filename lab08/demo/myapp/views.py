from django.shortcuts import render

# Create your views here.
def home(request):
  return render(request, "home.html")

def loading(request):
  return render(request, "loading.html")

def login(request):
  return render(request, "loading.html")

def chatbot(request):
  return render(request, "chatbot.html")

def galerie(request):
  return render(request, 'galerie.html')

def register(request):
  return render(request, "register.html")

def universities(request):
  return render(request, "universities.html")