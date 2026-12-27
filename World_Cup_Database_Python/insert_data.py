#!/bin/python3

import psycopg
from csv import DictReader

with psycopg.connect(dbname="worldcup") as conn:
    with conn.cursor() as curr:
        # DB Clearing Logic: Checks if DB contains a record
        curr.execute("SELECT EXISTS (SELECT 1 FROM teams) OR EXISTS (SELECT 1 FROM games)")
        # If DB contains a record, we clear the DB
        if curr.fetchone()[0]:
            curr.execute("TRUNCATE teams, games RESTART IDENTITY")
            print("Database cleared.")
        # Otherwise, we skip clearing.
        else:
            print("Database is already empty.")

        # File Reading
        with open("games.csv", "r") as games_file:
            games = DictReader(games_file)
            for game in games:
                # Checks to see if winner and opponent exist
                curr.execute("SELECT name FROM teams WHERE name=%s", (game['winner'],))
                winner_name = curr.fetchone()
                curr.execute("SELECT name FROM teams WHERE name=%s", (game['opponent'],))
                opponent_name = curr.fetchone()
                # If both winner and opponent don't exist, add them to DB
                if not winner_name and not opponent_name:
                    curr.execute("INSERT INTO teams(name) VALUES(%s), (%s)", (game['winner'], game['opponent'],))
                    if curr.statusmessage == "INSERT 0 2":
                        print(f"Inserted Winner: {game['winner']} and Opponent: {game['opponent']} into teams.")
                # If winner doesn't exist, add it to DB
                elif not winner_name:
                    curr.execute("INSERT INTO teams(name) VALUES(%s)", (game['winner'],))
                    if curr.statusmessage == "INSERT 0 1":
                        print(f"Inserted Winner: {game['winner']} into table. Opponent: {game['opponent']} already exists.")
                # If opponent doesn't exist, add it to DB
                elif not opponent_name:
                    curr.execute("INSERT INTO teams(name) VALUES(%s)", (game['opponent'],))
                    if curr.statusmessage == "INSERT 0 1":
                        print(f"Inserted Opponent: {game['opponent']} into table. Winner: {game['winner']} already exists.")
                # If both winner and opponent exist, give log message and do nothing
                else:
                    print(f"Winner: {game['winner']} and Opponent: {game['opponent']} was previously inserted into teams.")

                # Get winner and opponent id
                curr.execute("SELECT team_id FROM teams WHERE name=%s", (game["winner"],))
                winner_id = curr.fetchone()
                curr.execute("SELECT team_id FROM teams WHERE name=%s", (game["opponent"],))
                opponent_id = curr.fetchone()
                # If winner_id or opponent_id not found print error statement
                if not winner_id or not opponent_id:
                    print("ERROR: incorrect name used.")
                else:
                    # At this point, insert into games table
                    curr.execute(
                        "INSERT INTO games(year, round, winner_id, opponent_id, winner_goals, opponent_goals) VALUES(%s, %s, %s, %s, %s, %s)",
                        (
                            game['year'], 
                            game['round'], 
                            winner_id[0], 
                            opponent_id[0], 
                            game['winner_goals'], 
                            game['opponent_goals'],
                        )
                    )
                    # If insert successful, print log statement
                    if curr.statusmessage == "INSERT 0 1":
                        print(f"{game['year']} {game['round']}: {game['winner']} vs {game['opponent']} ({game['winner_goals']}:{game['opponent_goals']}) INSERT SUCCESSFUL")

        # Test: Shows teams and their team_id
        '''
        print(
            curr.execute("SELECT * FROM teams").fetchall(),
            curr.execute("SELECT * FROM games").fetchall()
            )
        '''     