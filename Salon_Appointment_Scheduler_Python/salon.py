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

def main_menu(curr):
  # Menu display
  curr.execute("SELECT * FROM services")
  service_options = curr.fetchall()
  # Prevents empty services table from causing infinite loop
  if not service_options:
    print("\nSorry, no services are currently available. Please try again later.")
    return

  service_id_selected = None
  # Generates list of services from db
  list_of_services = [str(option[0]) for option in service_options]
  # Ensures a valid service is selected
  while service_id_selected not in list_of_services:
    # Prints error message after first iteration of loop
    if service_id_selected is not None:
      print("\nI could not find that service. What service would you like today?")
    # Display list of menu options
    [print(f"{option[0]}) {option[1]}") for option in service_options]
    # Ask user which service they need
    service_id_selected = input()
  # Progesses towards making the appointment
  service_booking(curr, service_id_selected)

# Returns customer name, id and service name
def customer_info(curr, service_id_selected):
  customer_phone = ""
  invalid_phone_number = True
  # Ensures a valid phone number
  while invalid_phone_number:
    # Get customer phone number, strip() removes trailing and leading blankspaces
    customer_phone = input("\nWhat is your phone number?\n").strip()
    # Validates current inputed phone number
    invalid_phone_number = not customer_phone.isdecimal() or len(customer_phone) != 10
    # Outputs error message if the number failed to validate
    if invalid_phone_number:
        print("\nInvalid phone number. Please enter 10 digits without spaces or special characters.")
    
  # Get customer ID tuple
  curr.execute("SELECT customer_id FROM customers WHERE phone = %s", (customer_phone,))
  customer_id = curr.fetchone()
  # If customer ID doesnt exist add a new customer to customers table
  if not customer_id:
    customer_name = ""
    # Ensures populated customer name
    while not customer_name:
      # Get customer name and validate against empty
      customer_name = input("\nI don't have a record for that phone number, what's your name?\n").strip()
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

  return customer_name, customer_id, service_name_selected

# Handles appoint schedulin  
def service_booking(curr, service_id_selected):
  # Get customer info
  customer_name, customer_id, service_name_selected = customer_info(curr, service_id_selected)

  # Ensures populated service time
  service_time = ""
  while not service_time: 
    # Prompt user for time for service
    service_time = input(f"\nWhat time would you like your {service_name_selected}, {customer_name}?\n").strip()
  
  # Insert appointment into appointments table
  curr.execute("INSERT INTO appointments(customer_id, service_id, time) VALUES(%s, %s, %s)", (customer_id, service_id_selected, service_time,))
  if curr.statusmessage == "INSERT 0 1":
    print(f"\nI have put you down for a {service_name_selected} at {service_time}, {customer_name}. Take care!")
   
def main():
  with psycopg.connect(dbname="salon") as conn:
    with conn.cursor() as curr:
      # truncate(curr)
      # Start of salon
      print("\n~~~~~ MY SALON ~~~~~\n\nWelcome to Our Salon, how can I help you?\n")
      main_menu(curr)

if __name__ == "__main__":
    main()