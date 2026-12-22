#!/bin/python3

import psycopg

# Start of script
with psycopg.connect(dbname="worldcup") as conn:
    with conn.cursor() as cur:
        # Question 1
        print("\nTotal number of goals in all games from winning teams:")
        # Response 1
        cur.execute("SELECT SUM(winner_goals) FROM games")
        print(cur.fetchone()[0])
        
        # Question 2
        print("\nTotal number of goals in all games from both teams combined:")
        # Response 2
        cur.execute("SELECT SUM(winner_goals + opponent_goals) FROM games")
        print(cur.fetchone()[0])

        # Question 3
        print("\nAverage number of goals in all games from the winning teams:")
        # Response 3
        cur.execute("SELECT AVG(winner_goals) FROM games")
        print(cur.fetchone()[0])

        # Question 4
        print("\nAverage number of goals in all games from the winning teams rounded to two decimal places:")
        # Response 4
        cur.execute("SELECT ROUND(AVG(winner_goals), 2) FROM games")
        print(cur.fetchone()[0])

        # Question 5
        print("\nAverage number of goals in all games from both teams:")
        # Response 5
        cur.execute("SELECT AVG(winner_goals + opponent_goals) FROM games")
        print(cur.fetchone()[0])

        # Question 6
        print("\nMost goals scored in a single game by one team:")
        # Response 6
        cur.execute("SELECT MAX(winner_goals) FROM games")
        print(cur.fetchone()[0])

        # Question 7
        print("\nNumber of games where the winning team scored more than two goals:")
        # Response 7
        cur.execute("SELECT COUNT(game_id) FROM games WHERE winner_goals > 2")
        print(cur.fetchone()[0])

        # Question 8
        print("\nWinner of the 2018 tournament team name:")
        # Response 8
        cur.execute("SELECT name FROM teams JOIN games ON teams.team_id = games.winner_id WHERE year = 2018 AND round = 'Final'")
        print(cur.fetchone()[0])

        # Question 9
        print("\nList of teams who played in the 2014 'Eighth-Final' round:")
        # Response 9
        cur.execute("SELECT name FROM teams JOIN games ON teams.team_id = games.winner_id OR teams.team_id = games.opponent_id WHERE year = 2014 AND round = 'Eighth-Final' ORDER BY name")
        for output in cur:
            print(output[0])

        # Question 10
        print("\nList of unique winning team names in the whole data set:")
        # Response 10
        cur.execute("SELECT DISTINCT(name) FROM teams JOIN games ON teams.team_id = games.winner_id ORDER BY name")
        for output in cur:
            print(output[0])

        # Question 11
        print("\nYear and team name of all the champions:")
        # Response 11
        cur.execute("SELECT year, name FROM teams JOIN games ON teams.team_id = games.winner_id WHERE round = 'Final' ORDER BY year")
        for output in cur:
            print(f"{output[0]}|{output[1]}")
        
        # Question 12
        print("\nList of teams that start with 'Co':")
        # Response 12
        cur.execute("SELECT name FROM teams WHERE name LIKE 'Co%'")
        for output in cur:
            print(output[0])
