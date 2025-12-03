"""
Project: CineBook Ultimate
Author: Gottapu Pavan
"""

# --- CLASS 1: THE MOVIE ---
class Movie:
    def __init__(self, title):
        self.title = title
        self.seat_map = {
            "A1": 500, "A2": 500,
            "B1": 300, "B2": 300,
            "C1": 200, "C2": 200
        }

    def show_seats(self):
        print(f"\n--- 📺 {self.title} SEATS ---")
        if not self.seat_map:
            print("❌ HOUSEFULL!")
        else:
            for seat, price in self.seat_map.items():
                print(f" 💺 [{seat}] : ₹{price}")
        print("-" * 30)

    def book_specific_seat(self, seat_num):
        if seat_num in self.seat_map:
            price = self.seat_map[seat_num]
            del self.seat_map[seat_num]
            return price
        else:
            return None

# --- CLASS 2: THE USER ---
class User:
    def __init__(self, name):
        self.name = name
        self.history = []

    def add_booking(self, movie, seat, cost):
        self.history.append({"Movie": movie, "Seat": seat, "Price": cost})
        print(f"🎉 Success! {self.name} booked Seat {seat} for ₹{cost}.")

    def show_history(self):
        print(f"\n📜 {self.name}'s Bookings:")
        if not self.history:
            print("   (No bookings yet)")
        else:
            for item in self.history:
                print(f"   ✅ {item['Movie']} | Seat: {item['Seat']} | ₹{item['Price']}")

# ==========================================
# --- MAIN DRIVER CODE ---
# ==========================================

if __name__ == "__main__":
    # 1. Setup Movies
    m1 = Movie("Pushpa 2")
    m2 = Movie("Game Changer")
    theater = {"1": m1, "2": m2}

    # 2. Setup User Database (OUTSIDE THE LOOP)
    all_users_db = {} 

    # --- OUTER LOOP: LOGIN SCREEN ---
    while True:
        print("\n=== 🔐 LOGIN SCREEN ===")
        username = input("Enter your Name (or 'exit' to close): ").strip()
        
        if username.lower() == 'exit':
            break

        # Check if user exists
        current_user = None
        if username in all_users_db:
            print(f"👋 Welcome back, {username}!")
            current_user = all_users_db[username]
        else:
            print(f"🆕 Creating new account for {username}...")
            current_user = User(username)
            all_users_db[username] = current_user

        # --- INNER LOOP: USER SESSION (Must be indented!) ---
        while True:
            print(f"\n--- 👤 User: {current_user.name} ---")
            print("1. Pushpa 2")
            print("2. Game Changer")
            print("3. My History")
            print("4. Logout")
            
            choice = input("Choice: ")

            if choice == "4":
                print(f"Logging out {current_user.name}...")
                break # Breaks inner loop, goes back to Login

            elif choice == "3":
                current_user.show_history()

            elif choice in theater:
                selected_movie = theater[choice]
                selected_movie.show_seats()
                seat = input("Enter Seat (e.g. A1): ")
                
                cost = selected_movie.book_specific_seat(seat)
                if cost:
                    current_user.add_booking(selected_movie.title, seat, cost)
                else:
                    print("❌ Error: Seat taken or invalid.")
            else:
                print("Invalid choice, try again.")