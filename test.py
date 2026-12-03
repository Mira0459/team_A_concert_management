import time

performers = [
    {
        "name": "SOOBIN HOANG SON",
        "songs": "Không Xi Nhê, Giá Như, Dancing in The Dark, Vinh Quang Đang Chờ Ta",
        "fee": "$50,000",
        "time": "22:00 - 22:55"
    },
    {
        "name": "7UPPERCUTS",
        "songs": "Yêu, Trốn Tìm, Bài Ca Con Gà, DOPAMINE",
        "fee": "$5,000",
        "time": "19:00 - 19:55"
    },
    {
        "name": "PHUNG KHANH LINH",
        "songs": "Em Đau, Hôm Nay Tôi Buồn, Anh Là Thằng Tồi, Cảm Ơn Người Đã Thức Cùng Tôi",
        "fee": "$30,000",
        "time": "20:00 - 20:55"
    },
    {
        "name": "DAM VINH HUNG",
        "songs": "Xin Lỗi Tình Yêu, Bình Minh Sẽ Mang Em Đi, Tình Ơi Xin Ngủ Yên, Nếu Như Ta Chẳng Còn",
        "fee": "$40,000",
        "time": "21:00 - 21:45"
    }
]


def main_menu():
    print("""
                                  WELCOME TO
    
                            ♫★YEAR END FESTIVAL 2026★♫
                                CIS COMPANY © 2026
    """)
    print("         SOOBIN HOANG SON - 7UPPERCUTS - PHUNG KHANH LINH - DAM VINH HUNG")
    print("""
                             ------------------------------
    
                        30 DEC 2026 | START FROM 19.00 - 23.00
    
                        NONE STADIUM 123 ANYWHERE ST., ABC CITY
    
    """)
    print("    |                    |                      |                   |")
    print("    |  1 - CHECK TICKET  |  2 - GET TICKET NOW  |     3 - STAFF     |")
    print("    |                    |                      |                   |")
    print()


def check_ticket():
    print("\n========== CHECK TICKET ==========")

    ticket = input("ENTER TICKET ID: ").upper()
    seat = input("ENTER SEAT NUMBER: ").upper()
    print("\nCHECKING TICKET...")
    time.sleep(2)

    available_seats = [
        "A1", "A2", "A3", "A4", "A5",
        "B1", "B2", "B3", "B4", "B5",
        "C1", "C2", "C3", "C4", "C5"
    ]

    if ticket.startswith("CIS1702") and seat in available_seats:
        print("\n========== TICKET VERIFIED ==========")
        print("TICKET ID:", ticket)
        print("SEAT:", seat)
        print("STATUS: VALID")
        print("WELCOME TO YEAR END FESTIVAL 2026!")
        print("=====================================")
    else:
        print("\nINVALID TICKET!")
        print("WRONG TICKET ID OR SEAT NUMBER.")
        print("RETURNING TO MAIN MENU...")
        time.sleep(2)


def get_ticket():
    print("GET TICKET NOW")

    name = input("ENTER YOUR NAME: ").upper()
    print("""==============================================================
            
    ---------------------------SEAT MAP---------------------------

                        STAGE

    VVIP ( $99 )     A1   A2   A3   A4   A5       G
    FAN  ( $69 )     B1   B2   B3   B4   B5       A
    FUN  ( $49 )     C1   C2   C3   C4   C5       T
                                                    E

    ----------------------- TICKET PRIVILEGES --------------------

    VVIP - Very Important Person
    • Exclusive event access card provided by the organizer.
    • Receive 20 bonus points upon registration.

    FAN - Festival Fan
    • Official event access card provided by the organizer.
    • Receive 5 bonus points upon registration.

    FUN - Festival Explorer
    • Official event access card provided by the organizer.
    • Receive a 5% discount voucher on your first purchase at any
    participating vendor.

    ==============================================================
    """)
    seat = input("                Input Your Comfort Seat: ").upper()
    available_seats = [
        "A1", "A2", "A3", "A4", "A5",
        "B1", "B2", "B3", "B4", "B5",
        "C1", "C2", "C3", "C4", "C5"
    ]
    if seat in available_seats:
        if seat.startswith("A"):
            price = 99
            ticket_type = "VVIP"
        elif seat.startswith("B"):
            price = 69
            ticket_type = "FAN"
        else:
            price = 49
            ticket_type = "FUN"

        print("\n========== CONFIRM YOUR SEAT ==========")
        print("NAME:", name)
        print("SEAT:", seat)
        print("TICKET TYPE:", ticket_type)
        print("PRICE: $", price)
        print("=======================================")

        confirm = input("CONFIRM YOUR SEAT? (Y/N): ").upper()

        if confirm == "Y":
            print("\n========== PAYMENT METHOD ==========")
            print("1 - CASH")
            print("2 - CARD")
            print("====================================")

            payment = input("SELECT PAYMENT METHOD: ").upper()
            if payment == "1":
                print("\n========== CASH PAYMENT ==========")
                print("TOTAL PRICE: $", price)

                cash = float(input("ENTER CASH RECEIVED: $"))

                if cash < price:
                    print("\nINSUFFICIENT CASH!")
                    print("YOU STILL NEED: $", price - cash)
                    print("RETURNING TO MAIN MENU...")
                    time.sleep(2)
                    return

                change = cash - price

                print("\nPAYMENT SUCCESSFUL!")
                print("CASH RECEIVED: $", cash)
                print("TOTAL PRICE: $", price)
                print("YOUR CHANGE: $", change)

            elif payment == "2":
                card_number = input("ENTER 8-DIGIT CARD NUMBER: ")

                if not card_number.isdigit() or len(card_number) != 8:
                    print("INVALID CARD NUMBER!")
                    print("RETURNING TO MAIN MENU...")
                    time.sleep(2)
                    return

                card_name = input("ENTER NAME ON CARD: ").strip().upper()

                if card_name != name.strip().upper():
                    print("CARDHOLDER NAME DOES NOT MATCH TICKET NAME!")
                    print("PAYMENT FAILED.")
                    time.sleep(2)
                    return

                print("\nPAYMENT SUCCESSFUL!")

            else:
                print("INVALID PAYMENT METHOD!")

        elif confirm == "N":
            print("SEAT SELECTION CANCELLED.")
        else:
            print("INVALID CONFIRMATION.")
    else:
        print("INVALID SEAT! PLEASE SELECT A SEAT FROM THE SEAT MAP.")


def view_lineup(performer_list):
    print("\n--- CURRENT LINEUP DETAILS ---")
    if not performer_list:
        print("NO PERFORMERS IN THE LINEUP.")
        time.sleep(1.5)
        return

    for i, p in enumerate(performer_list, 1):
        print(f"\n{i}. ARTIST: {p['name']}")
        print(f"   SONGS : {p['songs']}")
        print(f"   FEE   : {p['fee']}")
        print(f"   TIME  : {p['time']}")
        print("-" * 40)
    time.sleep(2)


def add_performer(performer_list):
    print("\n--- ADD NEW PERFORMER ---")
    name = input("ENTER ARTIST NAME: ").upper()
    songs = input("ENTER SONG LIST: ")
    fee = input("ENTER CATCH/FEE (e.g., $4,000): ")
    perf_time = input("ENTER PERFORMANCE TIME (e.g., 20:30 - 21:15): ")

    new_artist = {
        "name": name,
        "songs": songs,
        "fee": fee,
        "time": perf_time,
    }
    performer_list.append(new_artist)
    print(f"SUCCESSFULLY ADDED {name} TO THE LINEUP!")
    time.sleep(1.5)


def select_performer_index(performer_list, prompt_text):
    for i, p in enumerate(performer_list, 1):
        print(f"{i}. {p['name']}")

    try:
        idx = int(input(prompt_text)) - 1
        if 0 <= idx < len(performer_list):
            return idx
        print("INVALID INDEX!")
    except ValueError:
        print("PLEASE ENTER A VALID NUMBER!")
    return None


def remove_performer(performer_list):
    print("\n--- REMOVE PERFORMER ---")
    if not performer_list:
        print("NO PERFORMERS TO REMOVE.")
        time.sleep(1.5)
        return

    rem_idx = select_performer_index(performer_list, "ENTER THE NUMBER OF THE ARTIST TO REMOVE: ")
    if rem_idx is not None:
        removed = performer_list.pop(rem_idx)
        print(f"REMOVED {removed['name']} FROM THE LINEUP.")
    time.sleep(1.5)


def edit_performer(performer_list):
    print("\n--- EDIT PERFORMER INFORMATION ---")
    if not performer_list:
        print("NO PERFORMERS TO EDIT.")
        time.sleep(1.5)
        return

    edit_idx = select_performer_index(performer_list, "ENTER THE NUMBER OF THE ARTIST TO EDIT: ")
    if edit_idx is not None:
        artist = performer_list[edit_idx]
        print(f"EDITING: {artist['name']}")

        new_name = input(f"NEW NAME [{artist['name']}]: ").upper()
        if new_name:
            artist["name"] = new_name

        new_songs = input(f"NEW SONGS [{artist['songs']}]: ")
        if new_songs:
            artist["songs"] = new_songs

        new_fee = input(f"NEW FEE [{artist['fee']}]: ")
        if new_fee:
            artist["fee"] = new_fee

        new_time = input(f"NEW TIME [{artist['time']}]: ")
        if new_time:
            artist["time"] = new_time

        print("PERFORMER INFORMATION UPDATED SUCCESSFULLY!")
    time.sleep(1.5)


def staff():
    print("\n========== STAFF LOGIN ==========")

    password = input("ENTER STAFF PASSWORD: ")

    if password == "tton-dangcaps1tg":
        print("\nACCESS GRANTED!")
        print("WELCOME TO STAFF MANAGEMENT SYSTEM")

        while True:
            print("""
    ========== PERFORMER MANAGEMENT ==========
    1 - VIEW LINEUP DETAILS (Songs, Fee, Time)
    2 - ADD NEW PERFORMER
    3 - REMOVE PERFORMER
    4 - EDIT PERFORMER INFORMATION
    5 - LOGOUT / RETURN TO MAIN MENU
    ==========================================
    """)

            staff_choice = input("SELECT STAFF OPTION: ")
            if staff_choice == "1":
                view_lineup(performers)
            elif staff_choice == "2":
                add_performer(performers)
            elif staff_choice == "3":
                remove_performer(performers)
            elif staff_choice == "4":
                edit_performer(performers)
            elif staff_choice == "5":
                print("LOGGING OUT FROM STAFF SYSTEM...")
                time.sleep(1)
                break
            else:
                print("INVALID OPTION! PLEASE CHOOSE FROM 1 TO 5.")
    else:
        print("Wrong Password!")
        time.sleep(1.5)


def main():
    while True:
        main_menu()
        choice = input("ENTER NUMBER TO SELECT AN OPTION: ")
        if choice == "1":
            check_ticket()
        elif choice == "2":
            get_ticket()
        elif choice == "3":
            staff()
        elif choice == "0":
            break


if __name__ == "__main__":
    main()