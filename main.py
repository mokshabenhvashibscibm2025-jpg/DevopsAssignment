# ============================================================
#   BOOKMYSHOW - Movie Ticket Booking System
#   Concepts: list, dictionary, tuple, for loop, while loop,
#             if else, try except, functions
# ============================================================


# -------------------- DATA --------------------

movies_list = []        # list of movie names
movies_data = {}        # dictionary of movie details
bookings    = {}        # dictionary of all bookings
customer_bookings = {}  # dictionary of customer wise bookings

booking_number = 1      # to generate booking id
MAX_TICKETS    = 6      # max tickets per booking


# -------------------- HELPER FUNCTIONS --------------------

def generate_booking_id():
    global booking_number
    bid = "BMS" + str(booking_number)
    booking_number = booking_number + 1
    return bid


def create_seats(total):
    seats = {}
    row_letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
    row = 0
    col = 1
    for i in range(total):
        if col > 10:
            col = 1
            row = row + 1
        seat_id = row_letters[row] + str(col)
        seats[seat_id] = "O"
        col = col + 1
    return seats


def count_free_seats(name):
    count = 0
    for seat in movies_data[name]["seats"]:
        if movies_data[name]["seats"][seat] == "O":
            count = count + 1
    return count


def print_seat_map(name):
    print("")
    print("  Seat Map:  O = Free   X = Booked")
    print("")
    seats = movies_data[name]["seats"]
    row_dict = {}
    for sid in seats:
        row_letter = sid[0]
        if row_letter not in row_dict:
            row_dict[row_letter] = []
        row_dict[row_letter].append(sid)
    for row_letter in sorted(row_dict):
        line = "  " + row_letter + "  "
        for sid in sorted(row_dict[row_letter]):
            line = line + seats[sid] + "  "
        print(line)
    print("")


# -------------------- STAFF FUNCTIONS --------------------

def add_one_movie():
    print("")
    print("--------------------------------------------------")
    print("             ADD NEW MOVIE")
    print("--------------------------------------------------")

    name = input("  Movie name        : ")
    if name == "":
        print("  [!] Name cannot be empty.")
        return
    if name in movies_list:
        print("  [!] Movie already exists.")
        return

    try:
        total_seats  = int(input("  Total seats       : "))
        ticket_price = int(input("  Ticket price (Rs) : "))
    except ValueError:
        print("  [!] Please enter numbers only.")
        return

    if total_seats <= 0 or ticket_price <= 0:
        print("  [!] Seats and price must be greater than 0.")
        return

    timings_input = input("  Show timings (e.g. 10AM, 2PM, 6PM) : ")
    timings_list  = timings_input.split(",")
    timings = []
    for t in timings_list:
        t = t.strip()
        if t != "":
            timings.append(t)

    if len(timings) == 0:
        print("  [!] At least one timing is required.")
        return

    timings_tuple = tuple(timings)

    movies_list.append(name)
    movies_data[name] = {
        "total_seats"  : total_seats,
        "booked_seats" : 0,
        "ticket_price" : ticket_price,
        "timings"      : timings_tuple,
        "seats"        : create_seats(total_seats),
        "ratings"      : [],
        "customers"    : []
    }

    print("")
    print("  [OK] Movie added successfully!")
    print("  Name    :", name)
    print("  Seats   :", total_seats)
    print("  Price   : Rs", ticket_price)
    print("  Timings :", timings_tuple)


def add_many_movies():
    print("")
    print("--------------------------------------------------")
    print("           ADD MULTIPLE MOVIES")
    print("--------------------------------------------------")

    try:
        count = int(input("  How many movies do you want to add? : "))
    except ValueError:
        print("  [!] Please enter a valid number.")
        return

    if count <= 0:
        print("  [!] Number must be greater than 0.")
        return

    added   = 0
    skipped = 0

    for i in range(count):
        print("")
        print("  --- Movie " + str(i + 1) + " of " + str(count) + " ---")

        name = input("  Movie name        : ")
        if name == "":
            print("  [!] Name empty. Skipping.")
            skipped = skipped + 1
            continue
        if name in movies_list:
            print("  [!] Already exists. Skipping.")
            skipped = skipped + 1
            continue

        try:
            total_seats  = int(input("  Total seats       : "))
            ticket_price = int(input("  Ticket price (Rs) : "))
        except ValueError:
            print("  [!] Invalid input. Skipping.")
            skipped = skipped + 1
            continue

        if total_seats <= 0 or ticket_price <= 0:
            print("  [!] Values must be greater than 0. Skipping.")
            skipped = skipped + 1
            continue

        timings_input = input("  Show timings (comma separated) : ")
        timings_list  = timings_input.split(",")
        timings = []
        for t in timings_list:
            t = t.strip()
            if t != "":
                timings.append(t)

        if len(timings) == 0:
            print("  [!] No timings given. Skipping.")
            skipped = skipped + 1
            continue

        movies_list.append(name)
        movies_data[name] = {
            "total_seats"  : total_seats,
            "booked_seats" : 0,
            "ticket_price" : ticket_price,
            "timings"      : tuple(timings),
            "seats"        : create_seats(total_seats),
            "ratings"      : [],
            "customers"    : []
        }
        print("  [OK] '" + name + "' added.")
        added = added + 1

    print("")
    print("  Done! Added:", added, "| Skipped:", skipped)


def remove_movie():
    print("")
    print("--------------------------------------------------")
    print("              REMOVE MOVIE")
    print("--------------------------------------------------")

    if len(movies_list) == 0:
        print("  No movies in the system.")
        return

    print("  Current movies:")
    for i in range(len(movies_list)):
        print("  [" + str(i + 1) + "] " + movies_list[i])

    name = input("  Enter movie name to remove : ")
    if name not in movies_list:
        print("  [!] Movie not found.")
        return

    confirm = input("  Are you sure? (yes / no) : ")
    if confirm != "yes":
        print("  Cancelled.")
        return

    movies_list.remove(name)
    del movies_data[name]

    ids_to_remove = []
    for bid in bookings:
        if bookings[bid]["movie"] == name:
            ids_to_remove.append(bid)
    for bid in ids_to_remove:
        del bookings[bid]

    print("  [OK] '" + name + "' removed successfully.")


def update_movie():
    print("")
    print("--------------------------------------------------")
    print("              UPDATE MOVIE")
    print("--------------------------------------------------")

    if len(movies_list) == 0:
        print("  No movies in the system.")
        return

    name = input("  Enter movie name to update : ")
    if name not in movies_list:
        print("  [!] Movie not found.")
        return

    d = movies_data[name]
    print("")
    print("  What do you want to update?")
    print("  [1] Ticket price  (Current: Rs " + str(d["ticket_price"]) + ")")
    print("  [2] Add more seats (Current: " + str(d["total_seats"]) + ")")
    print("  [3] Add show timing")

    choice = input("  Your choice : ")

    if choice == "1":
        try:
            new_price = int(input("  New ticket price (Rs) : "))
        except ValueError:
            print("  [!] Invalid input.")
            return
        if new_price <= 0:
            print("  [!] Price must be greater than 0.")
            return
        d["ticket_price"] = new_price
        print("  [OK] Price updated to Rs", new_price)

    elif choice == "2":
        try:
            extra = int(input("  How many seats to add : "))
        except ValueError:
            print("  [!] Invalid input.")
            return
        if extra <= 0:
            print("  [!] Must be greater than 0.")
            return
        row_letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
        row = d["total_seats"] // 10
        col = (d["total_seats"] % 10) + 1
        for i in range(extra):
            if col > 10:
                col = 1
                row = row + 1
            sid = row_letters[row] + str(col)
            d["seats"][sid] = "O"
            col = col + 1
        d["total_seats"] = d["total_seats"] + extra
        print("  [OK] Seats added. Total seats now:", d["total_seats"])

    elif choice == "3":
        new_timing = input("  Enter new timing : ")
        if new_timing == "":
            print("  [!] Timing cannot be empty.")
            return
        t_list = list(d["timings"])
        t_list.append(new_timing)
        d["timings"] = tuple(t_list)
        print("  [OK] Timing added:", new_timing)

    else:
        print("  [!] Invalid choice.")


def show_report():
    print("")
    print("--------------------------------------------------")
    print("              ADMIN REPORT")
    print("--------------------------------------------------")

    if len(movies_list) == 0:
        print("  No movies in the system yet.")
        return

    total_revenue = 0

    for name in movies_list:
        d   = movies_data[name]
        rev = 0
        for bid in bookings:
            if bookings[bid]["movie"] == name:
                rev = rev + bookings[bid]["total"]
        total_revenue = total_revenue + rev

        free = count_free_seats(name)

        if len(d["ratings"]) > 0:
            avg_rating = round(sum(d["ratings"]) / len(d["ratings"]), 1)
            rating_str = str(avg_rating) + " / 5"
        else:
            rating_str = "No ratings yet"

        print("")
        print("  Movie    :", name)
        print("  Total    :", d["total_seats"], "seats")
        print("  Booked   :", d["booked_seats"], "seats")
        print("  Free     :", free, "seats")
        print("  Revenue  : Rs", rev)
        print("  Rating   :", rating_str)
        print("  " + "-" * 36)

    print("")
    print("  Total Revenue of all movies : Rs", total_revenue)


def show_movie_customers():
    print("")
    print("--------------------------------------------------")
    print("           CUSTOMERS OF A MOVIE")
    print("--------------------------------------------------")

    name = input("  Enter movie name : ")
    if name not in movies_list:
        print("  [!] Movie not found.")
        return

    customers = movies_data[name]["customers"]
    if len(customers) == 0:
        print("  No customers have booked this movie yet.")
        return

    print("")
    print("  Customers who booked '" + name + "':")
    for i in range(len(customers)):
        print("  " + str(i + 1) + ". " + customers[i])


# -------------------- CUSTOMER FUNCTIONS --------------------

def view_all_movies():
    print("")
    print("--------------------------------------------------")
    print("              ALL MOVIES")
    print("--------------------------------------------------")

    if len(movies_list) == 0:
        print("  No movies available right now.")
        return

    for i in range(len(movies_list)):
        name  = movies_list[i]
        d     = movies_data[name]
        free  = count_free_seats(name)

        if free == 0:
            status = "HOUSEFUL"
        else:
            status = str(free) + " seats free"

        print("")
        print("  [" + str(i + 1) + "] " + name)
        print("      Status  :", status)
        print("      Price   : Rs", d["ticket_price"])
        print("      Timings :", d["timings"])


def search_movie():
    print("")
    print("--------------------------------------------------")
    print("              SEARCH MOVIE")
    print("--------------------------------------------------")

    keyword = input("  Enter movie name or keyword : ")
    if keyword == "":
        print("  [!] Keyword cannot be empty.")
        return

    found = []
    for name in movies_list:
        if keyword.lower() in name.lower():
            found.append(name)

    if len(found) == 0:
        print("  [!] No movie found with that keyword.")
        return

    print("")
    print("  Search results:")
    for name in found:
        d    = movies_data[name]
        free = count_free_seats(name)

        if free == 0:
            status = "HOUSEFUL"
        else:
            status = str(free) + " seats free"

        if len(d["ratings"]) > 0:
            avg = round(sum(d["ratings"]) / len(d["ratings"]), 1)
            rating_str = str(avg) + " / 5"
        else:
            rating_str = "No ratings"

        print("")
        print("  >> " + name)
        print("     Status  :", status)
        print("     Price   : Rs", d["ticket_price"])
        print("     Timings :", d["timings"])
        print("     Rating  :", rating_str)


def book_ticket():
    print("")
    print("--------------------------------------------------")
    print("              BOOK TICKET")
    print("--------------------------------------------------")

    if len(movies_list) == 0:
        print("  No movies available.")
        return

    view_all_movies()
    print("")

    name = input("  Enter movie name to book : ")
    if name not in movies_list:
        print("  [!] Movie not found.")
        return

    d = movies_data[name]

    if count_free_seats(name) == 0:
        print("  [!] Sorry! This movie is HOUSEFUL.")
        return

    print("")
    print("  Available timings:")
    for i in range(len(d["timings"])):
        print("  [" + str(i + 1) + "] " + d["timings"][i])

    try:
        timing_choice = int(input("  Choose timing number : "))
    except ValueError:
        print("  [!] Invalid input.")
        return

    if timing_choice < 1 or timing_choice > len(d["timings"]):
        print("  [!] Invalid timing choice.")
        return

    chosen_timing = d["timings"][timing_choice - 1]

    print_seat_map(name)

    try:
        qty = int(input("  How many tickets? (Max " + str(MAX_TICKETS) + ") : "))
    except ValueError:
        print("  [!] Invalid input.")
        return

    if qty <= 0:
        print("  [!] Minimum 1 ticket.")
        return
    if qty > MAX_TICKETS:
        print("  [!] You can book maximum " + str(MAX_TICKETS) + " tickets.")
        return
    if qty > count_free_seats(name):
        print("  [!] Not enough seats available.")
        return

    picked_seats = []
    for sid in d["seats"]:
        if d["seats"][sid] == "O":
            picked_seats.append(sid)
        if len(picked_seats) == qty:
            break

    for sid in picked_seats:
        d["seats"][sid] = "X"
    d["booked_seats"] = d["booked_seats"] + qty

    print("")
    print("  Enter name for each ticket holder:")
    ticket_names = []
    for i in range(qty):
        person_name = input("  Ticket " + str(i + 1) + " - Name : ")
        if person_name == "":
            print("  [!] Name cannot be empty. Booking cancelled.")
            for sid in picked_seats:
                d["seats"][sid] = "O"
            d["booked_seats"] = d["booked_seats"] - qty
            return
        ticket_names.append(person_name)

    total    = qty * d["ticket_price"]
    bid      = generate_booking_id()
    customer = ticket_names[0]

    bookings[bid] = {
        "customer"     : customer,
        "ticket_names" : ticket_names,
        "movie"        : name,
        "timing"       : chosen_timing,
        "seats"        : tuple(picked_seats),
        "qty"          : qty,
        "total"        : total
    }

    if customer not in customer_bookings:
        customer_bookings[customer] = []
    customer_bookings[customer].append(bid)

    if customer not in d["customers"]:
        d["customers"].append(customer)

    print("")
    print("  ==================================================")
    print("             BOOKING CONFIRMED!")
    print("  ==================================================")
    print("  Booking ID :", bid)
    print("  Movie      :", name)
    print("  Timing     :", chosen_timing)
    print("  Tickets    :", qty)
    print("  Price each : Rs", d["ticket_price"])
    print("  Total Paid : Rs", total)
    print("  --------------------------------------------------")
    for i in range(qty):
        print("  Seat", picked_seats[i], "->", ticket_names[i])
    print("  ==================================================")


def cancel_ticket():
    print("")
    print("--------------------------------------------------")
    print("              CANCEL TICKET")
    print("--------------------------------------------------")

    bid = input("  Enter Booking ID (e.g. BMS1) : ")
    if bid not in bookings:
        print("  [!] Booking ID not found.")
        return

    b = bookings[bid]
    print("")
    print("  Booking Details:")
    print("  Movie   :", b["movie"])
    print("  Timing  :", b["timing"])
    print("  Total   : Rs", b["total"])
    print("  Tickets:")
    for i in range(len(b["seats"])):
        print("  Seat", b["seats"][i], "->", b["ticket_names"][i])

    try:
        cancel_qty = int(input("\n  How many tickets to cancel (Total: " + str(b["qty"]) + ") : "))
    except ValueError:
        print("  [!] Invalid input.")
        return

    if cancel_qty <= 0 or cancel_qty > b["qty"]:
        print("  [!] Invalid number.")
        return

    cancel_names = []
    for i in range(cancel_qty):
        person = input("  Cancel ticket " + str(i + 1) + " - Name : ")
        if person not in b["ticket_names"]:
            print("  [!] '" + person + "' not found in this booking. Aborted.")
            return
        if person in cancel_names:
            print("  [!] '" + person + "' entered twice. Aborted.")
            return
        cancel_names.append(person)

    confirm = input("  Confirm cancel for " + str(cancel_names) + "? (yes / no) : ")
    if confirm != "yes":
        print("  Cancelled.")
        return

    released = []
    new_seats = []
    new_names = []

    for i in range(len(b["seats"])):
        if b["ticket_names"][i] in cancel_names:
            released.append(b["seats"][i])
        else:
            new_seats.append(b["seats"][i])
            new_names.append(b["ticket_names"][i])

    movie_name = b["movie"]
    for sid in released:
        movies_data[movie_name]["seats"][sid] = "O"
    movies_data[movie_name]["booked_seats"] = movies_data[movie_name]["booked_seats"] - cancel_qty

    refund = cancel_qty * movies_data[movie_name]["ticket_price"]

    if cancel_qty == b["qty"]:
        cust = b["customer"]
        if cust in customer_bookings:
            if bid in customer_bookings[cust]:
                customer_bookings[cust].remove(bid)
        del bookings[bid]
        print("  [OK] Full booking", bid, "cancelled.")
    else:
        b["seats"]        = tuple(new_seats)
        b["ticket_names"] = new_names
        b["qty"]          = b["qty"] - cancel_qty
        b["total"]        = b["total"] - refund
        print("  [OK] Partial cancellation done.")
        print("  Remaining tickets :", b["qty"])

    print("  Seats released    :", released)
    print("  Refund amount     : Rs", refund)


def view_booking_history():
    print("")
    print("--------------------------------------------------")
    print("           MY BOOKING HISTORY")
    print("--------------------------------------------------")

    name = input("  Enter your name : ")
    if name == "":
        print("  [!] Name cannot be empty.")
        return

    if name not in customer_bookings:
        print("  No bookings found for '" + name + "'.")
        return

    if len(customer_bookings[name]) == 0:
        print("  No bookings found for '" + name + "'.")
        return

    print("")
    print("  Bookings for", name)
    for bid in customer_bookings[name]:
        if bid not in bookings:
            continue
        b = bookings[bid]
        print("")
        print("  Booking ID :", bid)
        print("  Movie      :", b["movie"])
        print("  Timing     :", b["timing"])
        print("  Total Paid : Rs", b["total"])
        print("  Tickets:")
        for i in range(len(b["seats"])):
            print("  Seat", b["seats"][i], "->", b["ticket_names"][i])
        print("  " + "-" * 36)


def rate_movie():
    print("")
    print("--------------------------------------------------")
    print("              RATE MOVIE")
    print("--------------------------------------------------")

    name = input("  Enter movie name : ")
    if name not in movies_list:
        print("  [!] Movie not found.")
        return

    try:
        rating = int(input("  Give rating (1 to 5) : "))
    except ValueError:
        print("  [!] Invalid input.")
        return

    if rating < 1 or rating > 5:
        print("  [!] Rating must be between 1 and 5.")
        return

    movies_data[name]["ratings"].append(rating)
    avg = round(sum(movies_data[name]["ratings"]) / len(movies_data[name]["ratings"]), 1)
    print("  [OK] Rating saved!")
    print("  Average rating for '" + name + "' is now:", avg, "/ 5")


# -------------------- MENUS --------------------

def customer_menu():
    while True:
        print("")
        print("==================================================")
        print("               CUSTOMER PANEL")
        print("==================================================")
        print("  [1] View all movies")
        print("  [2] Search movie")
        print("  [3] View seat map")
        print("  [4] Book ticket")
        print("  [5] Cancel ticket")
        print("  [6] My booking history")
        print("  [7] Rate a movie")
        print("  [8] Back to main menu")
        print("--------------------------------------------------")

        choice = input("  Your choice : ")

        if choice == "1":
            view_all_movies()
        elif choice == "2":
            search_movie()
        elif choice == "3":
            n = input("  Enter movie name : ")
            if n in movies_list:
                print_seat_map(n)
            else:
                print("  [!] Movie not found.")
        elif choice == "4":
            book_ticket()
        elif choice == "5":
            cancel_ticket()
        elif choice == "6":
            view_booking_history()
        elif choice == "7":
            rate_movie()
        elif choice == "8":
            print("  Going back to main menu...")
            break
        else:
            print("  [!] Invalid choice. Please enter 1 to 8.")


def staff_menu():
    while True:
        print("")
        print("==================================================")
        print("            STAFF / ADMIN PANEL")
        print("==================================================")
        print("  [1] Add one movie")
        print("  [2] Add multiple movies")
        print("  [3] Remove a movie")
        print("  [4] Update movie details")
        print("  [5] View full report")
        print("  [6] View customers of a movie")
        print("  [7] Back to main menu")
        print("--------------------------------------------------")

        choice = input("  Your choice : ")

        if choice == "1":
            add_one_movie()
        elif choice == "2":
            add_many_movies()
        elif choice == "3":
            remove_movie()
        elif choice == "4":
            update_movie()
        elif choice == "5":
            show_report()
        elif choice == "6":
            show_movie_customers()
        elif choice == "7":
            print("  Going back to main menu...")
            break
        else:
            print("  [!] Invalid choice. Please enter 1 to 7.")


def main_menu():
    while True:
        print("")
        print("==================================================")
        print("   BOOKMYSHOW - MOVIE TICKET BOOKING SYSTEM")
        print("==================================================")
        print("  [1] Customer")
        print("  [2] Staff / Admin")
        print("  [3] Exit")
        print("--------------------------------------------------")

        choice = input("  Your choice : ")

        if choice == "1":
            customer_menu()
        elif choice == "2":
            staff_menu()
        elif choice == "3":
            print("")
            print("  Thank you for using BookMyShow. Goodbye!")
            print("")
            break
        else:
            print("  [!] Invalid choice. Please enter 1, 2, or 3.")


# -------------------- START --------------------

main_menu()