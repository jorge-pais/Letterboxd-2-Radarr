from bs4 import BeautifulSoup
import logging
import re

from .movie import Movie

logger = logging.getLogger("letterboxd2radarr")

LETTERBOXD_BASE_URL = "https://letterboxd.com"

def getMoviesFromLetterboxdWatchlist(list_html: str):
    # i don't know if it is a good idea to have this initialized everywhere
    soup = BeautifulSoup(list_html, 'html.parser')

    items = soup.find_all('li', class_='griditem') # use this for the watchlist (want to watch and watched)
    # items = soup.find_all('li', class_='posteritem') # use this for regular lists

    films = []
    for item in items:
        poster = item.find('div', class_='react-component')
        if poster:
            film_name = str(poster.get('data-item-full-display-name') or '')
            film_id = str(poster.get('data-film-id') or '')
            film_rel_url = str(poster.get('data-item-link') or '')

            movie = Movie(
                name = film_name, 
                id = film_id, 
                url = f"{LETTERBOXD_BASE_URL}{film_rel_url}")
            films.append(movie)

    if not films:
        logger.warning(f"No movies were able to be scrapped from list")

    return films

# used for when a list has more than a single page
def getNumberOfPagesFromLetterboxd(list_html: str):
    soup = BeautifulSoup(list_html, 'html.parser')

    items = soup.find_all('li', class_='paginate-page')

    last = 1
    for item in items:
        link = item.find('a')
        if link:
            last = link.getText()
        
    return int(last)

# idk why but this regex isn't working withou the https://www. preamble
TMDB_RE = re.compile(r"https:\/\/www\.themoviedb\.org\/movie\/(\d*)\/")
IMDB_RE = re.compile(r"http:\/\/www\.imdb\.com\/title\/(tt\d*)\/")

def getIndividualMovieInfo(movie_html: str):
    soup = BeautifulSoup(movie_html, 'html.parser')

    items = soup.find_all('a', class_='micro-button track-event')

    tmdb = soup.find('a', class_='micro-button track-event', string = "TMDB")
    imdb = soup.find('a', class_='micro-button track-event', string = "IMDb")

    tmdb_id = None | int
    imdb_id = None | str

    if tmdb:
        # there are cases where this wouldn't match with anything
        # letterboxd as some tv shows, which are of the format:
        # https://www.themoviedb.org/tv/89905-normal-people
        result = TMDB_RE.match(str(tmdb.get('href')))
        if result:
            tmdb_id = int(result.group(1))

    if imdb:
        result = IMDB_RE.match(str(imdb.get('href')))
        if result:
            imdb_id = str(result.group(1))

    return tmdb_id, imdb_id

    # tmdb_url = str(tmdb[0]['href'])
    # print(tmdb_url)
    # result = TMDB_RE.match(tmdb_url)
    # if result:
    #     tmdb_id = result.group(1)
    # print(result)

