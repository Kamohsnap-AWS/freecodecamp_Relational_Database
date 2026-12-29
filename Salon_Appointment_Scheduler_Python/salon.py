#!/bin/python3

import psycopg

def truncate(curr):
   # DB Clearing Logic: Checks if DB contains a record
    curr.execute("SELECT EXISTS (SELECT 1 FROM customers) OR EXISTS (SELECT 1 FROM services) OR EXISTS (SELECT 1 FROM appointments)")
    # If DB contains a record, we clear the DB
    if curr.fetchone()[0]:
        curr.execute("TRUNCATE customers, services, appointments RESTART IDENTITY")
        print("Database cleared.")
        # Add current service options to services table and logs the outcome
        curr.execute("INSERT INTO services(name) VALUES('haircut'), ('color'), ('beardcut'), ('perm'), ('lineup')")
        print("Services updated.") if curr.statusmessage == "INSERT 0 5" else print("Error inserting services into the database.")
    # Otherwise, we skip clearing.
    else:
        print("Database is already empty.")

def main_menu(curr, error=None):
  # Allows us to print errors when we send them back to the menu.
  if error:
    print(error)
  # Menu display
  curr.execute("SELECT * FROM services")
  [print(f"{option[0]}) {option[1]}") for option in curr.fetchall()]
  service_id_selected = input()

  match service_id_selected:
    case "1"|"2"|"3"|"4"|"5":
        print("match")
    case _:
        main_menu(curr, "\nI could not find that service. What service would you like today?")
  
   
def main():
  with psycopg.connect(dbname="salon") as conn:
    with conn.cursor() as curr:
      # truncate(curr)
      # Start of salon
      print("\n~~~~~ MY SALON ~~~~~\n\nWelcome to Our Salon, how can I help you?\n")
      main_menu(curr)

main()

'''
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