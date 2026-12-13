# Laby z Django: Programowanie internetowe

Projekt Django `Lab0` zbiera wszystkie laby w jednym miejscu.
Strona główna (`/`) pokazuje kafelki, a każdy lab to osobna aplikacja.

Wersja online: https://26npiblauer.pythonanywhere.com/


## Lab 4: Django API + fetch() (aplikacja `lab_4`)

Kopia aplikacji z lab 1 i 2, rozbudowana o endpoint JSON i pobieranie danych przez JavaScript.

- Strona z danymi z API: `/lab-4/gallery/` (przycisk „Wczytaj dane”)
- Endpoint API: `/lab-4/api/movies/`
- Filtry: `?watched=true`, `?watched=false`, `?genre=horror` (można łączyć)

Uruchomienie (Python 3.13, Django 6.1):

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata lab4_movies
python manage.py runserver
```

## Lab 7: Bezpieczeństwo – XSS, CSRF, CORS (aplikacja `lab_7`)

Kopia aplikacji z lab 4 z formularzem dodawania filmu (POST + token CSRF) i konfiguracją CORS.

- Formularz i testy CSRF: `/lab-7/gallery/` (sekcja „Dodaj film”)
- Zapis filmu (POST): `/lab-7/api/movies/add/`
- Endpoint do testu CORS: `/lab-7/api/cors-test/`
- Testy automatyczne: `python manage.py test lab_7`

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata lab7_movies
python manage.py runserver
```

Test CORS (drugi terminal, inny port = inny origin):

```bash
cd lab_7/cors_test
python -m http.server 5500
```

Potem w przeglądarce: http://127.0.0.1:5500/test-cors.html
