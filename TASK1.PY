import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="slot_booking"
)
mycursor = mydb.cursor()

def show_available():
    print("\nAvailable Slots:")
    mycursor.execute("select * from slots where status='available'")
    data = mycursor.fetchall()

    if len(data) == 0:
        print("No slots available")
    else:
        for row in data:
            print("ID:", row[0], "| Time:", row[1])

def book():
    slot_id = input("Enter slot id to book: ")
    mycursor.execute("select status from slots where id=%s", (slot_id,))
    result = mycursor.fetchone()
    if result is None:
        print("Invalid slot id")
    elif result[0] == "booked":
        print("Sorry, already booked")
    else:
        mycursor.execute("update slots set status='booked' where id=%s", (slot_id,))
        mydb.commit()
        print("Slot booked successfully")

def show_booked():
    print("\nBooked Slots:")
    mycursor.execute("select * from slots where status='booked'")
    data = mycursor.fetchall()

    if len(data) == 0:
        print("No slots booked yet")
    else:
        for row in data:
            print("ID:", row[0], "| Time:", row[1])


while True:
    print("\n----- Slot Booking Menu -----")
    print("1. View Available Slots")
    print("2. Book a Slot")
    print("3. View Booked Slots")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        show_available()
    elif choice == "2":
        book()
    elif choice == "3":
        show_booked()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Wrong choice, try again")
