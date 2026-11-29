from django.shortcuts import render

# Lista labów na stronie głównej - każdy nowy lab dopisz tutaj
LABY = [
    {"nazwa": "Lab 1 i Lab 2", "opis": "Moje hobby", "url": "/lab1-i-lab2/"},
]


def home(request):
    return render(request, "home.html", {"laby": LABY})
