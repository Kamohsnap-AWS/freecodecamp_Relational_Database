#!/bin/bash

PSQL="psql -X --username=freecodecamp --dbname=ngg_database --no-align --tuples-only -c"

# Start of Script
SECRET_NUMBER=$(( $RANDOM % 1000 + 1)) # Generate secret number between 1 - 1000

# FEATURE 2: Main Function and Username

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
    echo $USERNAME
    # Check DB for username and gets user id if they exist
    USER_ID=$($PSQL "SELECT user_id FROM users WHERE username = '$USERNAME'")
    echo $USER_ID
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
      # If user was correct, let them know and exit the program
      if [[ $USER_GUESS -eq $SECRET_NUMBER ]]; then
        echo "You guessed it in $GUESS_COUNT tries. The secret number was $SECRET_NUMBER. Nice job!"
        # ADD information to the database before you exit
        exit 0
      # If special number was lower than guess
      elif [[ $USER_GUESS -gt $SECRET_NUMBER ]]; then
        echo "It's lower than that, guess again:"
      # If special number was higher than guess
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

: <<'PLAN'

# FEATURE 6: Database Integration
# - Establish the PostgreSQL connection.
# - Check whether the username exists.
# - Insert new users into the users table.
# - Display the appropriate welcome message.
# - Retrieve games played for returning users.
# - Retrieve the fewest guesses for returning users.
# - Record completed games in the games table.
# Commit: feat: integrate database and user statistics


# FINAL TESTING
# - Remove temporary testing functionality.
# - Verify all required output messages.
# - Test new and returning users.
# - Test valid and invalid inputs.
# - Verify database records.
# - Verify all freeCodeCamp checks pass.
# - Update the database dump.
# - Ensure the working tree is clean.
PLAN