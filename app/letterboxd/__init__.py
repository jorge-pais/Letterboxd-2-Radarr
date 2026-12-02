from .list import requestWatchlist, requestMovie
from .movie import Movie
from .parser import (
    getMoviesFromLetterboxdWatchlist,
    getNumberOfPagesFromLetterboxd,
    getIndividualMovieInfo
)

__all__ = [
    "requestWatchlist",
    "requestMovie",
    "Movie",
    "getNumberOfPagesFromLetterboxd",
    "getMoviesFromLetterboxdWatchlist",
    "getIndividualMovieInfo"
]
