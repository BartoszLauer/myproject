// lab 7 (z lab 4): pobieranie filmów z API Django przez fetch() i wstawianie ich do DOM

const panel = document.getElementById("api-panel");
const apiUrl = panel.dataset.apiUrl;           // adres z {% url %}, nie wpisany na sztywno
const button = document.getElementById("load-btn");
const watchedSelect = document.getElementById("filter-watched");
const genreSelect = document.getElementById("filter-genre");
const statusBox = document.getElementById("api-status");
const countBox = document.getElementById("api-count");
const results = document.getElementById("api-results");

button.addEventListener("click", loadMovies);

function showStatus(text, type) {
  statusBox.textContent = text;
  statusBox.className = "api-status api-status-" + type;
  statusBox.hidden = false;
}

function hideStatus() {
  statusBox.hidden = true;
  statusBox.textContent = "";
}

function buildUrl() {
  // filtr idzie do Django jako parametr URL, np. ?watched=true&genre=horror
  const params = new URLSearchParams();
  if (watchedSelect.value) params.set("watched", watchedSelect.value);
  if (genreSelect.value) params.set("genre", genreSelect.value);
  const query = params.toString();
  return query ? apiUrl + "?" + query : apiUrl;
}

async function loadMovies() {
  results.replaceChildren();          // czyścimy poprzednie wyniki
  countBox.hidden = true;
  showStatus("Ładowanie danych…", "loading"); //łądowanie
  button.disabled = true;

  try {
    const response = await fetch(buildUrl(), { headers: { Accept: "application/json" } });

    if (!response.ok) {
      throw new Error("serwer zwrócił błąd HTTP " + response.status);
    }

    const data = await response.json();   // tekst JSON -> obiekt JS

    if (data.items.length === 0) { //puste linie
      showStatus("Brak filmów dla wybranego filtra.", "empty");
      return;
    }

    hideStatus();
    countBox.textContent = "Znaleziono filmów: " + data.count;
    countBox.hidden = false;
    for (const movie of data.items) {
      results.append(createCard(movie));
    }
  } catch (error) {
    // TypeError = brak połączenia z serwerem (np. wyłączony runserver)
    const reason = error instanceof TypeError ? "brak połączenia z serwerem" : error.message;
    showStatus("Nie udało się pobrać danych: " + reason + ".", "error");
  } finally {
    button.disabled = false;
  }
}

function createCard(movie) {
  // lab 7 XSS: tekst z bazy tylko przez textContent (nie innerHTML) -> <script> nie wykona się
  const card = document.createElement("a");
  card.className = "poster";
  card.href = movie.url;

  const art = document.createElement("div");
  art.className = "poster-art";

  if (movie.poster) {
    const img = document.createElement("img");
    img.className = "poster-img";
    img.src = movie.poster;
    img.alt = "Plakat filmu " + movie.title;
    img.loading = "lazy";
    art.append(img);
  }

  const year = document.createElement("span");
  year.className = "poster-year";
  year.textContent = movie.year;

  const title = document.createElement("h3");
  title.textContent = movie.title;

  const genre = document.createElement("span");
  genre.className = "poster-genre";
  genre.textContent = movie.genre;

  art.append(year, title, genre);

  const info = document.createElement("div");
  info.className = "poster-info";

  const stars = document.createElement("span");
  stars.className = "stars";
  stars.textContent = "★".repeat(movie.rating) + "☆".repeat(5 - movie.rating);
  stars.title = movie.rating + "/5";

  const badge = document.createElement("span");
  badge.className = movie.watched ? "badge" : "badge badge-todo";
  badge.textContent = movie.watched ? "obejrzany" : "do obejrzenia";

  info.append(stars, badge);
  card.append(art, info);
  return card;
}


// ---------- LAB 7: zapis filmu przez POST z tokenem CSRF ----------

const form = document.getElementById("add-form");
const addStatus = document.getElementById("add-status");

function pokaz(tekst, typ) {
  addStatus.textContent = tekst;           // XSS: tekst, nie HTML
  addStatus.className = "api-status api-status-" + typ;
  addStatus.hidden = false;
}

async function wyslijFilm(token) {
  const dane = new FormData(form);
  dane.delete("csrfmiddlewaretoken");      // token wysyłam tylko w nagłówku X-CSRFToken
  const naglowki = {};
  if (token) naglowki["X-CSRFToken"] = token;
  return await fetch(form.action, { method: "POST", headers: naglowki, body: dane });
}

// zwykły zapis - z prawdziwym tokenem z formularza
form.addEventListener("submit", async (event) => {
  event.preventDefault();                  // bez przeładowania strony
  const response = await wyslijFilm(form.csrfmiddlewaretoken.value);
  if (response.status === 201) {
    const film = await response.json();
    pokaz("Zapisano film „" + film.title + "” (HTTP 201).", "ok");
    form.reset();
    loadMovies();                          // odśwież listę z API
  } else {
    pokaz("Nie zapisano: HTTP " + response.status + ".", "error");
  }
});

// testy CSRF - Django ma odpowiedzieć 403
document.getElementById("no-token-btn").addEventListener("click", async () => {
  const response = await wyslijFilm(null);
  pokaz("POST bez tokenu: HTTP " + response.status + " – Django odrzuciło żądanie, nic nie zapisano.", "error");
});

document.getElementById("bad-token-btn").addEventListener("click", async () => {
  const response = await wyslijFilm("zly-token-123");
  pokaz("POST ze złym tokenem: HTTP " + response.status + " – Django odrzuciło żądanie, nic nie zapisano.", "error");
});
