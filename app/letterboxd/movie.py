import logging

from dataclasses import dataclass
from ..flaresolverr import Flaresolverr

logger = logging.getLogger("letterboxd2radarr")

@dataclass
class Movie:
    name: str = ""
    id: str = ""
    # year: str
    url: str = ""
    # these ids are optional, and should be used to accuracy
    imdb: str = ""
    tmdb: str = ""

