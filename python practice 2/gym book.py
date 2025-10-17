Python 3.7.6 (tags/v3.7.6:43364a7ae0, Dec 18 2019, 23:46:00) [MSC v.1916 32 bit (Intel)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.bookings = []

    def book_slot(self, slot):
        self.bookings.append(slot)

class Booking:
    def __init__(self, time, activity):
        self.time = time
        self.activity = activity

class Gym:
    def __init__(self):
        self.users = []
        self.bookings = []

    def register_user(self, username, password):
        user = User(username, password)
        self.users.append(user)
        return user

    def login(self, username, password):
        for user in self.users:
            if user.username == username and user.password == password:
                return user
        return None

    def create_booking(self, user, time, activity):
        booking = Booking(time, activity)
        self.bookings.append(booking)
        user.book_slot(booking)
        return booking

    def view_bookings(self):
        return self.bookings

def main():
    gym = Gym()
    
    while True:
        print("Welcome to Gym Booking System")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            user = gym.register_user(username, password)
            print(f"User {user.username} registered successfully!")

        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            user = gym.login(username, password)

            if user:
                print(f"Welcome {user.username}!")
                while True:
                    print("1. Book Slot")
                    print("2. View Bookings")
                    print("3. Logout")
                    user_choice = input("Enter your choice: ")

                    if user_choice == "1":
                        time = input("Enter time slot (e.g., 10:00 AM): ")
                        activity = input("Enter activity (e.g., Yoga): ")
                        booking = gym.create_booking(user, time, activity)
                        print(f"Booking confirmed for {booking.activity} at {booking.time}")

                    elif user_choice == "2":
                        print("Your Bookings:")
                        for b in user.bookings:
                            print(f"{b.activity} at {b.time}")

                    elif user_choice == "3":
                        print("Logged out successfully!")
                        break
                    else:
                        print("Invalid choice, try again.")
            else:
                print("Invalid credentials!")

        elif choice == "3":
            print("Exiting system. Goodbye!")
            break

        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
