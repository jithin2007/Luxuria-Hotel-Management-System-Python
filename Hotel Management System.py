import mysql.connector as m
from datetime import datetime, date
import tkinter as tk
from tkinter import simpledialog

mydb = m.connect(host='localhost',user='root',passwd='qwerty',database='hotel')
cu = mydb.cursor()

if mydb.is_connected():
    print("SUCCESSFULLY CONNECTED")
mydb.autocommit = True


cu.execute('''CREATE TABLE IF NOT EXISTS guests (
    guest_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    phone_number VARCHAR(15) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    meal_booking BOOLEAN DEFAULT FALSE,
    taxi_booking BOOLEAN DEFAULT FALSE,
    experience_booking BOOLEAN DEFAULT FALSE,
    additional_info TEXT
)''')

cu.execute('''CREATE TABLE IF NOT EXISTS rooms (
    room_id INT AUTO_INCREMENT PRIMARY KEY,
    room_type VARCHAR(50) NOT NULL,
    price_per_night DECIMAL(10, 2) NOT NULL,
    total_rooms INT NOT NULL,
    available_rooms INT NOT NULL
)''')

cu.execute('''CREATE TABLE IF NOT EXISTS bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    guest_id INT,
    room_id INT,
    check_in_date DATE NOT NULL,
    check_out_date DATE NOT NULL,
    FOREIGN KEY (guest_id) REFERENCES guests(guest_id) ON DELETE CASCADE,
    FOREIGN KEY (room_id) REFERENCES rooms(room_id)
)''')

cu.execute('''CREATE TABLE IF NOT EXISTS archives (
    archive_id INT AUTO_INCREMENT PRIMARY KEY,
    guest_id INT,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    phone_number VARCHAR(15) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
)''')



cu.execute('SELECT COUNT(*) FROM rooms')
if cu.fetchone()[0] == 0:
    cu.execute('''INSERT INTO rooms (room_type, price_per_night, total_rooms, available_rooms) VALUES
    ('Single', 1000.00, 10, 10),
    ('Double', 1500.00, 5, 5),
    ('Deluxe Suite', 2500.00, 3, 3),
    ('Family Suite', 3000.00, 4, 4),
    ('Presidential Suite', 5000.00, 2, 2),
    ('Standard Room', 800.00, 8, 8),
    ('Executive Room', 2000.00, 6, 6),
    ('Honeymoon Suite', 4000.00, 2, 2),
    ('Budget Room', 600.00, 10, 10)
    ''')

    
def get_password():
    r = tk.Tk()
    r.withdraw()
    password = simpledialog.askstring("Password", "Enter your password:", show='*')
    r.destroy()
    return password

def register_guest():
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    phone_number = input("Enter phone number: ")
    email = input("Enter email: ")
    password = get_password()
    cu.execute('''INSERT INTO guests (first_name, last_name, phone_number, email, password)
                      VALUES (%s, %s, %s, %s, %s)''', (first_name, last_name, phone_number, email, password))
    print("Successfully registered. Kindly login.")

def archive(guest_id):
    
    cu.execute('''SELECT guest_id, first_name, last_name, phone_number, email, password
                 FROM guests WHERE guest_id = %s''', (guest_id,))
    guest = cu.fetchone()
    if guest:
        
        cu.execute('''INSERT INTO archives (guest_id, first_name, last_name, phone_number, email, password)
                     VALUES (%s, %s, %s, %s, %s, %s)''', (guest[0], guest[1], guest[2], guest[3], guest[4], guest[5]))
       
        cu.execute('DELETE FROM guests WHERE guest_id = %s', (guest_id,))

def login_guest():
    email = input("Enter your email: ")
    password = get_password()
    cu.execute('''SELECT guest_id FROM guests WHERE email = %s AND password = %s''', (email, password))
    guest = cu.fetchone()

    if guest:
        return guest[0]
    else:
        
        cu.execute('''SELECT guest_id FROM archives WHERE email = %s AND password = %s''', (email, password))
        archived_guest = cu.fetchone()
        if archived_guest:
            print("Welcome back!")
            return archived_guest[0]
        else:
            print("Invalid email or password.")
            return None

def reactivate_guest(guest_id):
    cu.execute('''SELECT first_name, last_name, phone_number, email, password
                 FROM archives WHERE guest_id = %s''', (guest_id,))
    guest = cu.fetchone()
    if guest:
        cu.execute('''INSERT INTO guests (guest_id, first_name, last_name, phone_number, email, password)VALUES (%s, %s, %s, %s, %s, %s)''', (guest_id, guest[0], guest[1], guest[2], guest[3], guest[4]))
        cu.execute('DELETE FROM archives WHERE guest_id = %s', (guest_id,))

def main_menu(guest_id):
    while True:
        print("\n****Luxuria By JM****")
        print("1. Book Room")
        print("2. Cancel Booking")
        print("3. Display My Bookings")
        print("4. Check Amenities")
        print("5. Check Offers")
        print("6. Book Meals")
        print("7. Book Taxi Service")
        print("8. Book Experiences")
        print("9. Logout")

        
        choice = int(input("Enter your choice: "))

        if choice == 1:
            book_room(guest_id)
        elif choice == 2:
            cancel_booking(guest_id)
        elif choice == 3:
            display_bookings(guest_id)
        elif choice == 4:
            print('Free Wi-Fi', 'Unlimited high-speed internet available in all rooms')
            print('Swimming Pool', 'Open from 6 AM to 10 PM'),
            print('Gym', 'Fully equipped gym available for guests')
        elif choice == 5:
            print('10% off on stays longer than 3 nights')
            print('Free breakfast with every booking')
        elif choice == 6:
            book_meal(guest_id)
        elif choice == 7:
            book_taxi(guest_id)
        elif choice == 8:
            book_experience(guest_id)
        elif choice == 9:
            archive_guest(guest_id)
            print("Logged out successfully.")
            break
        else:
            print("Invalid choice.")

def archive_guest(guest_id):
    cu.execute('''SELECT COUNT(*) FROM bookings WHERE guest_id = %s AND check_out_date >= %s''',
              (guest_id, date.today()))
    active_bookings = cu.fetchone()[0]
    if active_bookings == 0:
        archive(guest_id)

def book_room(guest_id):
    while True:
        print("\nSearch for a room:")
        print("1. By Room Type")
        print("2. By Price Range")
        print("3. View All Available Rooms")
        print("4. Back to Main Menu")

        search_choice = int(input("Enter your choice: "))

        if search_choice == 1:
            room_type = input("Enter room type to search: ")
            cu.execute('''SELECT room_id, room_type, price_per_night, available_rooms FROM rooms WHERE available_rooms > 0 AND room_type LIKE %s''', ('%' + room_type + '%',))
        elif search_choice == 2:
            min_price = float(input("Enter minimum price: "))
            max_price = float(input("Enter maximum price: "))
            
            cu.execute('''SELECT room_id, room_type, price_per_night, available_rooms FROM rooms WHERE available_rooms > 0 AND price_per_night BETWEEN %s AND %s''',(min_price, max_price))
        elif search_choice == 3:
            cu.execute('''SELECT room_id, room_type, price_per_night, available_rooms FROM rooms WHERE available_rooms > 0''')
        elif search_choice == 4:
            return
        else:
            print("Invalid choice.")
            continue

        rooms = cu.fetchall()
        if not rooms:
            print("No matching rooms found.")
            continue

        print("\nAvailable rooms:")
        for room in rooms:
            print(f"Room ID: {room[0]}, Type: {room[1]}, Price: {room[2]}, Available: {room[3]}")

        room_id = int(input("Enter the room ID you want to book (or 0 to cancel): "))

        if room_id == 0:
            return

        if not any(room[0] == room_id for room in rooms):
            print("Invalid room ID selected.")
            continue

        check_in_date = input("Enter check-in date (YYYY-MM-DD): ")
        check_out_date = input("Enter check-out date (YYYY-MM-DD): ")

        try:
            check_in = datetime.strptime(check_in_date, '%Y-%m-%d').date()
            check_out = datetime.strptime(check_out_date, '%Y-%m-%d').date()
            if check_out <= check_in:
                print("Check-out date must be after check-in date.")
                continue
        except ValueError:
            print("Invalid date format.")
            continue

        total_nights = (check_out - check_in).days

        cu.execute('''SELECT price_per_night FROM rooms WHERE room_id = %s''', (room_id,))
        room_price = cu.fetchone()[0]
        total_cost = room_price * total_nights

        if total_nights > 3:
            total_cost = float(total_cost)
            discount = 0.10 * total_cost
            total_cost -= discount
            print(f"Discount applied: {discount}")
           
        cu.execute('''INSERT INTO bookings (guest_id, room_id, check_in_date, check_out_date)
                         VALUES (%s, %s, %s, %s)''',
                      (guest_id, room_id, check_in_date, check_out_date))
            
        cu.execute('''UPDATE rooms SET available_rooms = available_rooms - 1 
                         WHERE room_id = %s''', (room_id,))
           
        cu.execute('SELECT LAST_INSERT_ID()')
        booking_id = cu.fetchone()[0]
        print(f"Room booked successfully! Your booking ID is {booking_id}.")
        print(f"Total bill: {total_cost}")
        break
        

def cancel_booking(guest_id):
    booking_id = input("Enter booking ID to cancel: ")

    if not booking_id.isdigit():
        print("Invalid booking ID.")
        return

    booking_id = int(booking_id)

    cu.execute('''SELECT room_id, check_out_date FROM bookings 
                 WHERE booking_id = %s AND guest_id = %s''',
              (booking_id, guest_id))
    booking = cu.fetchone()

    if not booking:
        print("Booking ID not found or does not belong to you.")
        return

    room_id, check_out_date = booking

    cu.execute('DELETE FROM bookings WHERE booking_id = %s', (booking_id,))
        
    cu.execute('UPDATE rooms SET available_rooms = available_rooms + 1 WHERE room_id = %s', (room_id,))
    print("Booking cancelled successfully.")
       
    if date.today() > check_out_date:
        archive_guest(guest_id)

def display_bookings(guest_id):
    cu.execute('''SELECT b.booking_id, r.room_type, b.check_in_date, b.check_out_date FROM bookings b JOIN rooms r ON b.room_id = r.room_id WHERE b.guest_id = %s''', (guest_id,))

    bookings = cu.fetchall()

    if not bookings:
        print("No bookings found.")
        return

    print("\nYour Bookings:")
    for booking in bookings:
        print(f"Booking ID: {booking[0]}, Room: {booking[1]}, Check-in: {booking[2]}, Check-out: {booking[3]}")

def active_booking(guest_id):
    cu.execute('''SELECT COUNT(*) FROM bookings WHERE guest_id = %s AND check_out_date > CURDATE()''', (guest_id,))
    return cu.fetchone()[0] > 0


def book_meal(guest_id):
    
    if not active_booking(guest_id):
        print("You must have an active booking to book meals.")
        return
    
    num_people = int(input("Enter the number of people: "))

    meal_preference = input("Enter meal preference (Veg/Non-Veg): ")

    cu.execute('''UPDATE guests SET meal_booking = TRUE, additional_info = CONCAT(IFNULL(additional_info, ''), 'Meals booked: ', %s, ' people, Preference: ', %s, '; ') WHERE guest_id = %s''',
                  (num_people, meal_preference, guest_id))
    print(f"{num_people} meals booked successfully with preference: {meal_preference}.")
    


def book_taxi(guest_id):
    
    if not active_booking(guest_id):
        print("You must have an active booking to book a taxi.")
        return
    
    taxi_type = input("Enter taxi type (e.g., Sedan, SUV): ")
    pickup_time = input("Enter pickup time (HH:MM): ")

    cu.execute('''UPDATE guests SET taxi_booking = TRUE, additional_info = CONCAT(IFNULL(additional_info, ''), 'Taxi booked: ', %s, ' at ', %s, '; ') WHERE guest_id = %s''',
                  (taxi_type, pickup_time, guest_id))
    print(f"{taxi_type} taxi booked successfully for {pickup_time}.")

def book_experience(guest_id):
    
    if not active_booking(guest_id):
        print("You must have an active booking to book experiences.")
        return
    
    experience = input("Enter the experience you want to book (e.g., Movie, Amusement Park): ")
    experience_time = input("Enter the time for the experience (HH:MM): ")

    cu.execute('''UPDATE guests SET experience_booking = TRUE, additional_info = CONCAT(IFNULL(additional_info, ''), 'Experience booked: ', %s, ' at ', %s, '; ') WHERE guest_id = %s''',
                  (experience, experience_time, guest_id))
    print(f"{experience} experience booked successfully for {experience_time}.")

def main():
    while True:
        print("\n****Welcome to the Luxuria Hotel****")
        print("1. Register Guest")
        print("2. Login")
        print("3. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            register_guest()
        elif choice == 2:
            guest_id = login_guest()
            if guest_id:

                cu.execute('SELECT * FROM guests WHERE guest_id = %s', (guest_id,))
                if not cu.fetchone():
                        reactivate_guest(guest_id)
                main_menu(guest_id)
        elif choice == 3:
            print("Thank you for using Luxuria Hotel Management System. Goodbye!")
            break
        else:
            print("Invalid choice.")

main()
