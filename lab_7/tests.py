from django.conf import settings
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from .models import Movie

XSS = "<script>alert('XSS')</script>"


# lab 7: testy bezpieczeństwa -> python manage.py test lab_7
class XssTests(TestCase):          # ZADANIE 1
    def setUp(self):
        Movie.objects.create(title=XSS, description=XSS, year=2026, genre="test", rating=3)

    def test_gallery_escapes_title(self):
        # szablon Django ma auto-escaping -> <script> zamienia się na &lt;script&gt;
        html = self.client.get(reverse("lab_7:gallery")).content.decode()
        self.assertNotIn(XSS, html)
        self.assertIn("&lt;script&gt;alert(&#x27;XSS&#x27;)&lt;/script&gt;", html)

    def test_detail_escapes_description(self):
        movie = Movie.objects.get(title=XSS)
        html = self.client.get(reverse("lab_7:movie_detail", args=[movie.pk])).content.decode()
        self.assertNotIn(XSS, html)

    def test_api_returns_plain_text(self):
        # API oddaje tekst tak jak jest, a JS wstawia go przez textContent
        data = self.client.get(reverse("lab_7:api_movies")).json()
        self.assertEqual(data["items"][0]["title"], XSS)


class CsrfTests(TestCase):         # ZADANIE 2
    def setUp(self):
        # enforce_csrf_checks=True -> klient testowy sprawdza CSRF tak jak przeglądarka
        self.client = Client(enforce_csrf_checks=True)
        self.url = reverse("lab_7:api_add_movie")
        self.data = {"title": "Krzyk", "genre": "horror", "year": 1996,
                     "rating": 4, "description": "Test zapisu.", "watched": "on"}

    def get_token(self):
        # wejście na galerię ustawia cookie csrftoken (przez {% csrf_token %})
        self.client.get(reverse("lab_7:gallery"))
        return self.client.cookies["csrftoken"].value

    def test_post_with_token_saves(self):
        token = self.get_token()
        response = self.client.post(self.url, self.data, HTTP_X_CSRFTOKEN=token)
        self.assertEqual(response.status_code, 201)
        self.assertTrue(Movie.objects.filter(title="Krzyk").exists())

    def test_post_without_token_403(self):
        self.get_token()
        response = self.client.post(self.url, self.data)
        self.assertEqual(response.status_code, 403)
        self.assertFalse(Movie.objects.filter(title="Krzyk").exists())

    def test_post_with_bad_token_403(self):
        self.get_token()
        response = self.client.post(self.url, self.data, HTTP_X_CSRFTOKEN="zly-token-123")
        self.assertEqual(response.status_code, 403)
        self.assertFalse(Movie.objects.filter(title="Krzyk").exists())

    def test_get_not_allowed(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)

    def test_bad_data_400(self):
        token = self.get_token()
        response = self.client.post(self.url, {"title": "", "year": 1500}, HTTP_X_CSRFTOKEN=token)
        self.assertEqual(response.status_code, 400)

    def test_csrf_middleware_on(self):
        self.assertIn("django.middleware.csrf.CsrfViewMiddleware", settings.MIDDLEWARE)


class CorsTests(TestCase):         # ZADANIE 3
    url = "/lab-7/api/cors-test/"

    def test_allowed_origin_gets_header(self):
        response = self.client.get(self.url, HTTP_ORIGIN="http://127.0.0.1:5500")
        self.assertEqual(response["Access-Control-Allow-Origin"], "http://127.0.0.1:5500")
        self.assertEqual(response.json()["status"], "ok")

    def test_other_origin_no_header(self):
        response = self.client.get(self.url, HTTP_ORIGIN="http://127.0.0.1:5501")
        self.assertNotIn("Access-Control-Allow-Origin", response)

    @override_settings(CORS_ALLOWED_ORIGINS=[])
    def test_removed_origin_no_header(self):
        response = self.client.get(self.url, HTTP_ORIGIN="http://127.0.0.1:5500")
        self.assertNotIn("Access-Control-Allow-Origin", response)

    def test_cors_only_for_lab7_api(self):
        response = self.client.get("/lab-4/api/movies/", HTTP_ORIGIN="http://127.0.0.1:5500")
        self.assertNotIn("Access-Control-Allow-Origin", response)


class CookieTests(TestCase):       # ZADANIE 4
    def test_session_cookie_settings(self):
        self.assertTrue(settings.SESSION_COOKIE_HTTPONLY)
        self.assertEqual(settings.SESSION_COOKIE_SAMESITE, "Lax")
