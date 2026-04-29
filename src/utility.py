from nba_api.stats.endpoints import playercareerstats
from nba_api.stats.static import teams
from nba_api.stats.endpoints import leaguegamefinder
import pandas as pd
from datetime import date


def get_game_type(season_id):
    prefix = str(season_id)[0]
    game_types = {
        '1': 'Preseason',
        '2': 'Regular Season',
        '4': 'Playoffs',
        '5': 'Play-In'
    }
    return game_types.get(prefix, 'Unknown')

def get_regular_season_games(season = "", team_search = ""):
    season = get_season(season)
    nba_teams = teams.get_teams()
    # Select the dictionary for the Celtics, which contains their team ID
    team_search = [team for team in nba_teams if team["abbreviation"] == team_search][0]

    team_id = team_search["id"]

    gamefinder = leaguegamefinder.LeagueGameFinder(team_id_nullable = team_id)

    games = gamefinder.get_data_frames()[0]

    season_games = games[games["SEASON_ID"].str[1:] == "2025"]

    regular_season_games = season_games[season_games["SEASON_ID"].str[0] =="2"]


    print(f"games: {regular_season_games }")

    return regular_season_games
    

def get_season(season = "latest"):

    year = date.today().year
    nba_teams = teams.get_teams()
    # Select the dictionary for the Celtics, which contains their team ID
    warriors = [team for team in nba_teams if team["abbreviation"] == "GSW"][0]

    gsw_id = warriors["id"]

    gamefinder = leaguegamefinder.LeagueGameFinder(team_id_nullable=gsw_id)

    games = gamefinder.get_data_frames()[0]
    
    return games.head(1).SEASON_ID.values[0][1:]


