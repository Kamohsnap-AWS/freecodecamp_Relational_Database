#!/bin/bash

: <<'PLAN'
# FEATURE 1: Random Number Generation
# - Generate a random integer between 1 and 1000.
# - Store the secret number in a variable.
# - Test random number generation.
# Commit: feat: generate random secret number


# FEATURE 2: Main Function and Username
# - Create the MAIN function.
# - Prompt the user to enter their username.
# - Read and validate username input (1-22 characters).
# - Reprompt if input is invalid.
# Commit: feat: create main function and validate username


# FEATURE 3: Guess Input and Validation
# - Prompt the user to guess the secret number.
# - Read the user's input.
# - Validate that the input is an integer.
# - Display the appropriate message for invalid input.
# Commit: feat: implement guess input and validation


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