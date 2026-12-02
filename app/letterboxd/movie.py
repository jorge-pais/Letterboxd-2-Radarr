import logging

from dataclasses import dataclass
from ..flaresolverr import Flaresolverr

logger = logging.getLogger("letterboxd2radarr")

@dataclass
class Movie:
    name: str = ""
    id: str = ""
    url: str = ""
    imdb: str = ""
    tmdb: str = ""

