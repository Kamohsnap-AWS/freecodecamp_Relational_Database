#!/bin/bash

PSQL="psql -X --username=freecodecamp --dbname=periodic_table --no-align --tuples-only -c"

# Start of Script
MAIN() {
  # If no input is given, ask for user input
  if [[ -z $1 ]]; then
    echo "Please provide an element as an argument."
  # Checks for atomic number (numeric non zero integer)
  elif [[ $1 =~ ^[0-9]+$ && $1 -ne 0 ]]; then
    ATOMIC_NUMBER=$($PSQL "SELECT atomic_number FROM elements WHERE atomic_number = $1")
    ELEMENT_INFO
  # Checks for element symbol (up to two letter string with first being capitalized) 
  elif [[ $1 =~ ^[A-Z][a-z]?$ ]]; then
    ATOMIC_NUMBER=$($PSQL "SELECT atomic_number FROM elements WHERE symbol = '$1'")
    ELEMENT_INFO
  # Checks for element name (up to forty letter string with first being capitalized)
  elif [[ $1 =~ ^[A-Z][a-z]{3,39}$ ]]; then
    ATOMIC_NUMBER=$($PSQL "SELECT atomic_number FROM elements WHERE name = '$1'")
    ELEMENT_INFO
  else
    echo "Invalid input provided. Please enter a valid elements atomic #, name or symbol."
  fi
}

# If the input validation checks and the database cant find the element, lets the user know and exits the script
ELEMENT_INFO() {
  if [[ -z $ATOMIC_NUMBER ]]; then
    echo "I could not find that element in the database."
    exit 1
  else
    echo $($PSQL "SELECT atomic_number, name, symbol, type, atomic_mass, melting_point_celsius, boiling_point_celsius FROM elements JOIN properties USING(atomic_number) JOIN types USING(type_id) WHERE atomic_number = $ATOMIC_NUMBER") | (
    IFS="|" read ATOMIC_NUMBER NAME SYMBOL TYPE ATOMIC_MASS MELTING_POINT BOILING_POINT
    echo "The element with atomic number $ATOMIC_NUMBER is $NAME ($SYMBOL). It's a $TYPE, with a mass of $ATOMIC_MASS amu. $NAME has a melting point of $MELTING_POINT celsius and a boiling point of $BOILING_POINT celsius."
    )
  fi
}

MAIN "$1"
