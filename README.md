# Laby z Django: Programowanie internetowe

Projekt Django `Lab0` zbiera wszystkie laby w jednym miejscu.
Strona główna (`/`) pokazuje kafelki, a każdy lab to osobna aplikacja.

Wersja online: https://26npiblauer.pythonanywhere.com/

## Lab 1 i Lab 2: Moje hobby (aplikacja `lab1_i_lab2`)

Temat: moje hobby, czyli **IT (programowanie, administrowanie systemami) i oglądanie filmów**.
W lab 2 galeria filmów nie jest już wpisana w kod: filmy są w bazie SQLite i pobierane przez ORM.

| Adres | Widok | Szablon |
|---|---|---|
| `/lab1-i-lab2/` | `home` | `lab1_i_lab2/home.html` |
| `/lab1-i-lab2/about/` | `about` | `lab1_i_lab2/about.html` |
| `/lab1-i-lab2/gallery/` | `gallery` | `lab1_i_lab2/gallery.html` |
| `/lab1-i-lab2/gallery/<id>/` | `movie_detail` | `lab1_i_lab2/movie_detail.html` |
| `/admin/` | panel administracyjny Django | |

Wszystkie strony dziedziczą po `lab1_i_lab2/base.html` (nagłówek, menu, stopka).
Własny CSS z Flexboxem: `lab1_i_lab2/static/lab1_i_lab2/style.css`.

### Model `Movie`

| Pole | Typ | Opis |
|---|---|---|
| `title` | `CharField` | tytuł filmu |
| `description` | `TextField` | opis |
| `year` | `PositiveIntegerField` | rok premiery (1888–2100) |
| `watched` | `BooleanField` | obejrzany / do obejrzenia |
| `genre` | `CharField` | gatunek |
| `rating` | `PositiveSmallIntegerField` | ocena 1–5 |
| `poster` | `CharField` | ścieżka do plakatu w `static` |

Galeria pokazuje najpierw obejrzane filmy, posortowane od najwyższej oceny, oraz liczbę filmów.
Nieistniejący film (np. `/lab1-i-lab2/gallery/99999/`) zwraca 404.

## Jak uruchomić

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Następnie otwórz http://127.0.0.1:8000/lab1-i-lab2/

Przykładowe filmy są już w `db.sqlite3`. Na pustej bazie można je wczytać poleceniem
`python manage.py loaddata movies`.
