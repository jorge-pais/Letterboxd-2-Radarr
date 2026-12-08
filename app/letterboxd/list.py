import logging
import datetime as dt
import sqlite3 # perhaps make this abstracted ?? maybe dumb?

from pathlib import Path
from dataclasses import asdict

from .movie import Movie
from .parser import getMoviesFromLetterboxdWatchlist, getNumberOfPagesFromLetterboxd, getIndividualMovieInfo
from ..flaresolverr import Flaresolverr
from ..config import CONFIG_DIR

logger = logging.getLogger("letterboxd2radarr")

LETTERBOXD_BASE_URL = "https://letterboxd.com"

class Watchlist():
    movies : list[Movie]
    user : str
    url : str
    last_sync : dt.datetime 
    database : Path
    # db_file : None # sqlite3 - perhaps this should responsability of another class

    def __init__(self, user: str):
        self.user = user
        self.url = f"{LETTERBOXD_BASE_URL}/{self.user}/watchlist"
        self.database = CONFIG_DIR / f"watchlist-{self.user}.db"

        if self.database.exists():
            logger.info("database already exists")

    def request(self, flare: Flaresolverr):
        logger.info(f"Sending request for watchlist page")

        watchlist_page = flare.request_url(self.url)
        if not watchlist_page:
            logger.error(f"Couldn't get watchlist page {self.url}")
            return None

        logger.debug(f"Webpage \n {watchlist_page}")

        self.movies = getMoviesFromLetterboxdWatchlist(watchlist_page)
        pages = getNumberOfPagesFromLetterboxd(watchlist_page)
        
        if pages > 1:
            for page in range(2, pages + 1):
                logger.info(f"Sending request for watchlist page {page}")
                url = f"{self.url}/page/{page}"
                watchlist_page = flare.request_url(url)
                if not watchlist_page:
                    break

                self.movies += getMoviesFromLetterboxdWatchlist(watchlist_page)

        # return self.movies

    def initDatabase(self):
        con = sqlite3.connect(self.database)

        con.execute("CREATE TABLE movies(title, id, url, imdb, tmdb)")

        con.executemany(
            "INSERT INTO movies (title, id, url, imdb, tmdb) VALUES (:name, :id, :url, :imdb, :tmdb)",
            [asdict(m) for m in self.movies]
        )
        con.commit()
        con.close()


def requestWatchlist(user: str, flare: Flaresolverr):
    url = f"{LETTERBOXD_BASE_URL}/{user}/watchlist"
    
    logger.info(f"Sending request for watchlist page")
    watchlist_page = flare.request_url(url)
    if not watchlist_page:
        return []

    logger.debug(f"Webpage \n {watchlist_page}")

    movies = getMoviesFromLetterboxdWatchlist(watchlist_page)
    pages = getNumberOfPagesFromLetterboxd(watchlist_page)
    
    if pages > 1:
        for page in range(2, pages + 1):
            logger.info(f"Sending request for watchlist page {page}")
            url = f"{LETTERBOXD_BASE_URL}/{user}/watchlist/page/{page}"
            watchlist_page = flare.request_url(url)
            if not watchlist_page:
                break

            movies = movies + getMoviesFromLetterboxdWatchlist(watchlist_page)

    return movies

def requestMovie(url: str, flare: Flaresolverr):
    logger.info(f"Sending movie page request")
    
    movie_page = flare.request_url(url)
    if not movie_page:
        logger.error(f"Couldn't request movie page for {url}")
        return None
    

    print(getIndividualMovieInfo(movie_page))
