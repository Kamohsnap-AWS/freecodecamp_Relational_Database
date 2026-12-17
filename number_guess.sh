#!/bin/bash

PSQL="psql -X --username=freecodecamp --dbname=ngg_database --no-align --tuples-only -c"

# Start of Script
SECRET_NUMBER=$(( $RANDOM % 1000 + 1)) # Generate secret number between 1 - 1000

MAIN_MENU() {
  # Prints error messages sent to main menu
  if [[ $1 ]]; then
    echo $1
  fi

  # Prompt username and capture response
  echo "Enter your username:"
  read USERNAME
  # Ensures username is between 1 and 22 characters
  if [[ $USERNAME =~ ^.{1,22}$ ]]; then
    # Check DB for username and gets user id if they exist
    USER_ID=$($PSQL "SELECT user_id FROM users WHERE username = '$USERNAME'")
    # If they dont exist, add a new user to users table
    if [[ -z $USER_ID ]]; then
      ADD_USER_RESULT=$($PSQL "INSERT INTO users(username) VALUES('$USERNAME')")
      # Check if insert was successful
      if [[ $ADD_USER_RESULT == 'INSERT 0 1' ]]; then
        # Get new user id
        USER_ID=$($PSQL "SELECT user_id FROM users WHERE username = '$USERNAME'")
        # Welcome new user
        echo "Welcome, $USERNAME! It looks like this is your first time here."
        # Start game
        GUESSING_GAME
      fi
    # If they exist welcome them and start the game
    else
      # Gets total games user played
      TOTAL_GAMES=$($PSQL "SELECT COUNT(game_id) FROM games WHERE user_id = $USER_ID")
      # Gets best score they achieved
      BEST_GAME=$($PSQL "SELECT MIN(time_to_win) FROM games WHERE user_id = $USER_ID")
      # Returning welcome message
      echo "Welcome back, $USERNAME! You have played $TOTAL_GAMES games, and your best game took $BEST_GAME guesses."
      # Start game
      GUESSING_GAME
    fi
  else
    # Restarts main menu with instructions for user
    MAIN_MENU "Username was empty. Please enter a valid username between 1-22 characters!"
  fi
}

GUESSING_GAME() {
  # Counter for number of attempts so far
  GUESS_COUNT=1
  # Prompt user for a guess
  echo "Guess the secret number between 1 and 1000:"
  # Starts loop
  while true; do
    # Store user guess
    read USER_GUESS
    # Validate user guess ensuring its a number between 1 and 1000
    if [[ $USER_GUESS =~ ^[0-9]{1,4}$ && $USER_GUESS -ge 1 && $USER_GUESS -le 1000 ]]; then
      # Compare user guess to secret number
      if [[ $USER_GUESS -eq $SECRET_NUMBER ]]; then
        # If user was correct: Congratulate them, Store the game in DB and Exit the program
        echo "You guessed it in $GUESS_COUNT tries. The secret number was $SECRET_NUMBER. Nice job!"
        # ADD information to the database before you exit
        ADD_GAME_RESULT=$($PSQL "INSERT INTO games(user_id, time_to_win) VALUES($USER_ID, $GUESS_COUNT)")
        exit 0
      elif [[ $USER_GUESS -gt $SECRET_NUMBER ]]; then
        echo "It's lower than that, guess again:"
      else
        echo "It's higher than that, guess again:"
      fi
    # Response for an invalid input
    else
      echo "That is not an integer, guess again:"
    fi
    # Increments counter at the end of loop
    (( GUESS_COUNT++ ))
  done
}

MAIN_MENU
