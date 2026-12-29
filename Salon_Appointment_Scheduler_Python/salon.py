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
        customer_info(curr, service_id_selected)
    case _:
        main_menu(curr, "\nI could not find that service. What service would you like today?")

# Aquires customer phone number, id and name if needed
def customer_info(curr, service_id_selected):
  # Get customer phone number, strip() removes trailing and leading blankspaces
  customer_phone = input("\nWhat is your phone number? (10 digits, no spaces or special characters)\n").strip()
  # If phone number is empty goes to menu
  if not customer_phone:
    main_menu(curr, "Empty Phone Number, restarting menu for you to try again.")
    return 1
  elif not customer_phone.isdecimal() or len(customer_phone) != 10:
    main_menu(curr, "Invalid Phone Number, restarting menu for you to try again. (10 digits, no spaces or special characters)")
    return 2
  else:
    # Get customer ID tuple
    curr.execute("SELECT customer_id FROM customers WHERE phone = %s", (customer_phone,))
    customer_id = curr.fetchone()
    
    # If customer ID doesnt exist add a new customer to customers table
    if not customer_id:
      customer_name = input("\nI don't have a record for that phone number, what's your name?\n")
      # Create new customer
      curr.execute("INSERT INTO customers(phone, name) VALUES(%s, %s) RETURNING customer_id", (customer_phone, customer_name,))
      customer_id = curr.fetchone()[0]
    else:
      # Reassign customer id to the value instead of tuple
      customer_id = customer_id[0]
      # Get existing customer name
      curr.execute("SELECT name FROM customers WHERE customer_id = %s", (customer_id,))
      customer_name = curr.fetchone()[0]

    # Get selected service name
    curr.execute("SELECT name FROM services WHERE service_id = %s", (service_id_selected,))
    service_name_selected = curr.fetchone()[0]

    print(service_id_selected, customer_name, customer_id)
     

def services(curr):
  pass
   
def main():
  with psycopg.connect(dbname="salon") as conn:
    with conn.cursor() as curr:
      # truncate(curr)
      # Start of salon
      print("\n~~~~~ MY SALON ~~~~~\n\nWelcome to Our Salon, how can I help you?\n")
      main_menu(curr)

main()

'''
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