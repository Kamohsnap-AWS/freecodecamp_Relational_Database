#! /bin/bash

if [[ $1 == "test" ]]
then
  PSQL="psql --username=postgres --dbname=worldcuptest -t --no-align -c"
else
  PSQL="psql --username=freecodecamp --dbname=worldcup -t --no-align -c"
fi

# Do not change code above this line. Use the PSQL variable above to query your database.

# Clears DB
TRUNCATE_DB=$($PSQL "TRUNCATE teams, games RESTART IDENTITY")
if [[ $TRUNCATE_DB == 'TRUNCATE TABLE' ]]
then
  echo "Data successfully cleared."
fi

# Loops through each line in games.csv and insert required data into DB
cat games.csv | while IFS="," read YEAR ROUND WINNER OPPONENT WINNER_GOALS OPPONENT_GOALS
do
  if [[ $YEAR != 'year' ]]
  then
    # Query winner and opponent team names
    WINNER_TO_INSERT=$($PSQL "SELECT name FROM teams WHERE name='$WINNER'")
    OPPONENT_TO_INSERT=$($PSQL "SELECT name FROM teams WHERE name='$OPPONENT'")
    # Check if both team names exist
    if [[ -z $WINNER_TO_INSERT && -z $OPPONENT_TO_INSERT ]]
    then
      # Insert both teams into table
      INSERT_NAME_RESULT=$($PSQL "INSERT INTO teams(name) VALUES('$WINNER'), ('$OPPONENT')")
      # If insert successful print which team was inserted
      if [[ $INSERT_NAME_RESULT == "INSERT 0 2" ]]
      then
        echo "Inserted Winner: $WINNER and Opponent: $OPPONENT into teams."
      fi
    # Checks only if winner name exists
    elif [[ -z $WINNER_TO_INSERT ]]
    then
      # Insert only winner into table
      INSERT_NAME_RESULT=$($PSQL "INSERT INTO teams(name) VALUES('$WINNER')")
      # If insert successful print which team was inserted
      if [[ $INSERT_NAME_RESULT == "INSERT 0 1" ]]
      then
        echo "Inserted Winner: $WINNER into table. Opponent: $OPPONENT already exists."
      fi
    # Checks only if opponent name exists
    elif [[ -z $OPPONENT_TO_INSERT ]]
    then
      # Insert only opponent into table
      INSERT_NAME_RESULT=$($PSQL "INSERT INTO teams(name) VALUES('$OPPONENT')")
      # If insert successful print which team was inserted
      if [[ $INSERT_NAME_RESULT == "INSERT 0 1" ]]
      then
        echo "Inserted Opponent: $OPPONENT into table. Winner: $WINNER already exists."
      fi
    # If both teams already exist
    else
      echo "Winner: $WINNER and Opponent: $OPPONENT was previously inserted into teams."
    fi
    # Get Winner and Opponent ID
    WINNER_ID=$($PSQL "SELECT team_id FROM teams WHERE name = '$WINNER'")
    OPPONENT_ID=$($PSQL "SELECT team_id FROM teams WHERE name = '$OPPONENT'")
    # If winner_id or opponent_id not found print error statement
    if [[ -z $WINNER_ID || -z $OPPONENT_ID ]]
    then
      echo "ERROR: incorrect name used."
    else
      # Insert all game values into table
      INSERT_GAME_RESULT=$($PSQL "INSERT INTO games(year, round, winner_id, opponent_id, winner_goals, opponent_goals) VALUES($YEAR, '$ROUND', $WINNER_ID, $OPPONENT_ID, $WINNER_GOALS, $OPPONENT_GOALS)")
      # If insert successful print 
      if [[ $INSERT_GAME_RESULT == "INSERT 0 1" ]]
      then
        echo "$YEAR $ROUND: $WINNER vs $OPPONENT ($WINNER_GOALS:$OPPONENT_GOALS) INSERT SUCCESSFUL"
      fi
    fi
  fi
done

