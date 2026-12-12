# Laby z Django: Programowanie internetowe

Projekt Django `Lab0` zbiera wszystkie laby w jednym miejscu.
Strona główna (`/`) pokazuje kafelki, a każdy lab to osobna aplikacja.

Wersja online: https://26npiblauer.pythonanywhere.com/


login lauer haslo adminlauer albo laueradmin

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
