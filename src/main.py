from nba_api.stats.endpoints import playercareerstats
from nba_api.stats.static import teams
from nba_api.stats.endpoints import leaguegamefinder
import pandas as pd
import utility as u


#goal of the script, pull stephs stats for the last 10 games of the regular season
# Steph Curry
player_id ='201939'


nba_teams = teams.get_teams()
# Select the dictionary for the Celtics, which contains their team ID
warriors = [team for team in nba_teams if team["abbreviation"] == "GSW"][0]

gsw_id = warriors["id"]

gamefinder = leaguegamefinder.LeagueGameFinder(team_id_nullable=gsw_id)

games = gamefinder.get_data_frames()[0]




print( u.get_regular_season_games("2025", "GSW", "player_id") )

