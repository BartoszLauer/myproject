from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.templatetags.static import static
from django.urls import reverse

from .models import Movie

HOBBY_NAME = "IT i oglądanie filmów"
AUTHOR = "Bartosz Lauer"


def home(request):
    """Strona główna - przedstawienie hobby."""
    context = {
        "hobby_name": HOBBY_NAME,
        "author": AUTHOR,
        "description": (
            "Najwięcej czasu poza zajęciami spędzam przy komputerze. Nie chodzi o jedną "
            "konkretną rzecz: raz piszę kod, raz stawiam serwer, a raz po prostu sprawdzam, "
            "jak działa coś, o czym przeczytałem rano. Wieczorem odpoczywam przy filmie."
        ),
        "it_topics": [
            {
                "name": "Programowanie",
                "text": "Głównie Python. Teraz Django, bo chcę rozumieć, co się dzieje "
                        "między wpisaniem adresu a gotową stroną.",
            },
            {
                "name": "Administrowanie systemami",
                "text": "Linux, wirtualizacja, sieć. Lubię, gdy coś działa stabilnie, "
                        "i lubię też dojść do tego, dlaczego przestało.",
            },
            {
                "name": "Nowe rzeczy",
                "text": "Jak coś mnie zaciekawi, instaluję i testuję. Część zostaje na dłużej, "
                        "część ląduje w koszu po wieczorze.",
            },
        ],
        "movies_text": (
            "Mój ulubiony gatunek to horrory. Te klasyczne, jak Halloween z 1978 roku, "
            "i nowe, po których trudno zasnąć."
        ),
    }
    return render(request, "lab_4/home.html", context)


def about(request):
    """O mnie - czym zajmuję się w IT i czego używam."""
    context = {
        "hobby_name": HOBBY_NAME,
        "author": AUTHOR,
        "intro": (
            "W IT najbardziej wciąga mnie to, że zawsze jest coś nowego do sprawdzenia. "
            "Piszę kod, stawiam i utrzymuję systemy, "
            "a coraz więcej czasu poświęcam bezpieczeństwu: monitorowaniu i audytom."
        ),
        "skill_groups": [
            {"name": "Programowanie", "items": ["Python", "Django", "HTML", "CSS", "Git"]},
            {"name": "Systemy", "items": ["Linux", "Docker", "Proxmox", "sieci"]},
            {"name": "Bezpieczeństwo", "items": ["Wazuh", "audyty IT", "analiza logów"]},
        ],
        "facts": [
            {"question": "Do czego używam Dockera?",
             "answer": "Żeby szybko postawić usługę, przetestować ją i usunąć bez śmiecenia w systemie."},
            {"question": "Czym jest dla mnie Wazuh?",
             "answer": "Systemem, który zbiera logi z wielu maszyn i pokazuje, gdy dzieje się coś podejrzanego."},
            {"question": "Na czym polegają audyty?",
             "answer": "Na sprawdzeniu, jakie są zasoby, jak działają procesy i gdzie są luki, zanim znajdzie je ktoś inny."},
            {"question": "A po pracy?",
             "answer": "Horrory. Najlepiej takie, po których trudno zasnąć."},
        ],
    }
    return render(request, "lab_4/about.html", context)


def gallery(request):
    # lab 2: filmy z bazy, nie z listy w kodzie
    # obejrzane najpierw, potem od najlepszej oceny
    movies = Movie.objects.order_by("-watched", "-rating", "title")

    context = {
        "hobby_name": HOBBY_NAME,
        "author": AUTHOR,
        "movies": movies,
        "movies_count": movies.count(),
    }
    return render(request, "lab_4/gallery.html", context)


def movie_detail(request, pk):
    # pk przychodzi z adresu gallery/<int:pk>/
    try:
        movie = get_object_or_404(Movie, pk=pk)
    except Http404:
        # moja strona 404 zamiast żółtej strony Django (status dalej 404)
        context = {"hobby_name": HOBBY_NAME, "author": AUTHOR, "pk": pk}
        return render(request, "lab_4/404.html", context, status=404)

    context = {
        "hobby_name": HOBBY_NAME,
        "author": AUTHOR,
        "movie": movie,
    }
    return render(request, "lab_4/movie_detail.html", context)


def api_movies(request):
    # lab 4: te same filmy co w galerii, ale jako JSON dla fetch() w JS
    movies = Movie.objects.order_by("-watched", "-rating", "title")

    # filtr ?watched=true / ?watched=false -> ORM, nie ukrywanie w przeglądarce
    watched = request.GET.get("watched", "")
    if watched == "true":
        movies = movies.filter(watched=True)
    elif watched == "false":
        movies = movies.filter(watched=False)
    elif watched != "":
        return JsonResponse({"error": "Parametr watched musi mieć wartość true albo false."}, status=400)

    # filtr ?genre=thriller -> icontains łapie też "thriller / horror"
    genre = request.GET.get("genre", "").strip()
    if genre:
        movies = movies.filter(genre__icontains=genre)

    items = []
    for movie in movies:
        items.append({
            "id": movie.pk,
            "title": movie.title,
            "year": movie.year,
            "genre": movie.genre,
            "rating": movie.rating,
            "watched": movie.watched,
            "description": movie.description,
            "poster": static(movie.poster) if movie.poster else None,
            "url": reverse("lab_4:movie_detail", args=[movie.pk]),
        })

    data = {
        "count": len(items),
        "filters": {"watched": watched or None, "genre": genre or None},
        "items": items,
    }
    # ensure_ascii=False -> polskie znaki czytelne po otwarciu endpointu w przeglądarce
    return JsonResponse(data, json_dumps_params={"ensure_ascii": False})
