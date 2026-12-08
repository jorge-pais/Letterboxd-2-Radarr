import logging
import sys

import typer

from .letterboxd import Watchlist, requestMovie
from .radarr import Radarr 
from .flaresolverr import Flaresolverr

from .config import Config

app = typer.Typer(
    add_completion=False,
    no_args_is_help=True,
    help="Automatically import letterboxd movies into radarr"
)

logger = logging.getLogger("letterboxd2radarr")
file_handler = logging.FileHandler(filename='tmp.log')
stdout_handler = logging.StreamHandler(stream=sys.stdout)

@app.command()
def watchlist(
    user: str = typer.Argument(None, 
        help="User name to scrape"), 

    dry_run: bool = typer.Option(False, "--dry-run", 
        help="Scrapes letterboxd and won't add anything to radarr")

) -> None:
    """Scrape a user's watchlist from letterboxd and import it into radarr"""

    config = Config.load()
    print(config)

    radarr = Radarr(config.radarr, dry_run = dry_run)
    flaresolverr = Flaresolverr(config.flaresolverr)

    logger.info(f"Requesting watchlist for user {user}")
    watchlist = Watchlist(user)
    
    # watchlist.request(flaresolverr)
    #
    # if len(watchlist.movies) == 0:
    #     logger.error("No movies found in that watchlist")
    #     exit(1)
    #
    # logger.info("Creating watchlist database")
    # watchlist.initDatabase()
    #
    # logger.info("Adding movies to radarr now")
    # if not dry_run:
    #     for movie in watchlist.movies:
    #         logger.info(f"Searching for {movie.name}")
    #         radarr.searchMovieAndAdd(movie.name)


@app.command()
def list(url: str):
    """*not implemented yet*"""
    pass


# @app.command()
# def movie_parse_test():
#
#     config = Config.load()
#     print(config)
#
#     radarr = Radarr(config.radarr, dry_run = True)
#     radarr.listAllMovies()
#
#     # flaresolverr = Flaresolverr(config.flaresolverr)
#     # requestMovie("https://letterboxd.com/film/louis-theroux-the-settlers/", flaresolverr)


def main() -> None:
    logging.basicConfig(
        level = logging.INFO,
        handlers = [file_handler, stdout_handler],
        format='[%(asctime)s] %(name)s {%(filename)s:%(lineno)d} %(levelname)s - %(message)s'
    )
    app()

if __name__ == '__main__':
    main()
