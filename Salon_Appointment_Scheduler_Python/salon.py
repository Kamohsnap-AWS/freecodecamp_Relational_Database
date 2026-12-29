#!/bin/python3

print("hello world")



'''#!/bin/bash

PSQL="psql -X --username=freecodecamp --dbname=salon --no-align --tuples-only -c"

# Allows us to Truncate tables in DB when needed for testing
: <<'SETUP'
TRUNCATE_DB=$($PSQL "TRUNCATE customers, services, appointments RESTART IDENTITY")
if [[ $TRUNCATE_DB == 'TRUNCATE TABLE' ]]
then
  echo "Data successfully Truncated."
fi

# Adds current service option to menu
echo $($PSQL "INSERT INTO services(name) VALUES('haircut'), ('color'), ('beardcut'), ('perm'), ('lineup')")
SETUP

# Start of salon
echo -e "\n~~~~~ MY SALON ~~~~~\n"
echo -e "Welcome to Our Salon, how can I help you?\n"

MAIN_MENU() {
  # Allows us to print errors when we send them back to the menu.
  if [[ $1 ]]
  then
    echo -e "\n$1"
  fi
  # Menu display
  echo "$($PSQL "SELECT * FROM services")" | sed 's/|/) /'
  read SERVICE_ID_SELECTED

  case $SERVICE_ID_SELECTED in
    1|2|3|4|5) SERVICE ;;
    *) MAIN_MENU "I could not find that service. What would you like today?" ;;
  esac
}

# Aquires customer phone number, id and name if needed
CUSTOMER_INFO() {
  # Get customer phone number
  echo -e "\nWhat's your phone number?"
  read CUSTOMER_PHONE
  # If phone number is empty goes to menu
  if [[ -z $CUSTOMER_PHONE ]]
  then
    MAIN_MENU "Empty Phone Number, restarting menu for you to try again."
    return 1
  else
    # Get selected service name
    SERVICE_NAME_SELECTED=$($PSQL "SELECT name FROM services WHERE service_id = $SERVICE_ID_SELECTED")
    # Get customer ID
    CUSTOMER_ID=$($PSQL "SELECT customer_id FROM customers WHERE phone = '$CUSTOMER_PHONE'")
    # If customer ID doesnt exist add a new customer to table
    if [[ -z $CUSTOMER_ID ]]; then
      echo -e "\nI don't have a record for that phone number, what's your name?"
      read CUSTOMER_NAME
      INSERT_NAME_RESULT=$($PSQL "INSERT INTO customers(phone, name) VALUES('$CUSTOMER_PHONE', '$CUSTOMER_NAME')")
      # Now we can get customer ID
      CUSTOMER_ID=$($PSQL "SELECT customer_id FROM customers WHERE phone = '$CUSTOMER_PHONE'")
    else
      # Retrieves existing customer name
      CUSTOMER_NAME=$($PSQL "SELECT name FROM customers WHERE customer_id = $CUSTOMER_ID")
    fi
  fi
}

# Service option 1-5: haircut, color, beardcut, perm, lineup
SERVICE() {
  CUSTOMER_INFO || return # Gets customer info to process the service
  echo -e "\nWhat time would you like your $SERVICE_NAME_SELECTED, $CUSTOMER_NAME?"
  read SERVICE_TIME
  SERVICE_TIME_RESULT=$($PSQL "INSERT INTO appointments(customer_id, service_id, time) VALUES($CUSTOMER_ID, $SERVICE_ID_SELECTED, '$SERVICE_TIME')")
  if [[ $SERVICE_TIME_RESULT == "INSERT 0 1" ]]
  then
    echo -e "\nI have put you down for a $SERVICE_NAME_SELECTED at $SERVICE_TIME, $CUSTOMER_NAME."
  fi
}

MAIN_MENU
'''