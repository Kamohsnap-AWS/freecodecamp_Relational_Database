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
  # Prints error messages sent to guessing game function
  if [[ $1 ]]; then
    echo $1
  fi
  # Prompt user for a guess
  echo "Guess the secret number between 1 and 1000:"
  read USER_GUESS
  # Validate user guess ensuring its a number between 1 and 1000
  if [[ $USER_GUESS =~ ^[0-9]{1,4}$ && $USER_GUESS -ge 1 && $USER_GUESS -le 1000 ]]; then
    # Starts loop 
  else
    GUESSING_GAME "Not a valid number between 1 and 1000! Try again."
  fi
}


MAIN_MENU

: <<'PLAN'

# FEATURE 4: Guessing Loop
# - Initialize the number of tries.
# - Create a while loop.
# - Continue until the correct number is guessed.
# - Allow -1 to exit during development and testing.
# - Keep track of the number of tries.
# - Determine whether the guess is too high or too low.
# - Display the appropriate message and reprompt.
# - Validate each subsequent input.
# Commit: feat: implement guessing loop and counter


# FEATURE 5: Game Completion
# - Return the total number of tries.
# - Display the secret number and final winning message.
# - Terminate the game.
# Commit: feat: implement game completion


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