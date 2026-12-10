from django.shortcuts import render, redirect

from .forms import ReviewForm
from .models import Review


def loadingscreen(request):
    return render(request, "html/loading.html")


def login(request):
    return render(request, "html/login.html")


def register(request):
    return render(request, "html/register.html")


def home(request):
    reviews = Review.objects.all().order_by("-date")
    return render(request, "html/home.html", {"reviews": reviews})


def chatbot(request):
    return render(request, "html/chatbot.html")


def universities(request):
    return render(request, "html/universities.html")


def galerie(request):
    return render(request, "html/galerie.html")

    
def books(request):
    return render(request, "html/books.html")

    
def submit_review(request):
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = ReviewForm()
    return render(request, "html/submit_review.html", {"form": form})