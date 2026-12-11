import time

# ----------------------------- THUY ----------------------------------------------

start_time = time.perf_counter()
start_hour = 19
start_minute = 0

performers = [
    {
        "name": "SOOBIN HOANG SON",
        "songs": "Không Xi Nhê, Giá Như, Dancing in The Dark, Vinh Quang Đang Chờ Ta",
        "fee": "$50,000",
        "time": "22:00 - 22:55",
        22: "SOOBIN HOANG SON",
    },
    {
        "name": "7UPPERCUTS",
        "songs": "Yêu, Trốn Tìm, Bài Ca Con Gà, DOPAMINE",
        "fee": "$5,000",
        "time": "19:00 - 19:55",
        19: "7UPPERCUTS",
    },
    {
        "name": "PHUNG KHANH LINH",
        "songs": "Em Đau, Hôm Nay Tôi Buồn, Anh Là Thằng Tồi, Cảm Ơn Người Đã Thức Cùng Tôi",
        "fee": "$30,000",
        "time": "20:00 - 20:55",
        20: "PHUNG KHANH LINH",
    },
    {
        "name": "DAM VINH HUNG",
        "songs": "Xin Lỗi Tình Yêu, Bình Minh Sẽ Mang Em Đi, Tình Ơi Xin Ngủ Yên, Nếu Như Ta Chẳng Còn",
        "fee": "$40,000",
        "time": "21:00 - 21:45",
        21: "DAM VINH HUNG",
    }
]

stage_list = [
    {"Stage Name": "Main Stage",
     "Capacity": 25,
     "Location": "Outdoor Area", }
]

def check_timer(performers):
    elapsed = int(time.perf_counter() - start_time)
    total_seconds = start_minute * 60 + elapsed
    hours = start_hour + total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    print(f"\nCurrent running time: {hours:02d}:{minutes:02d}:{seconds:02d}")
    
    for performer in performers:
        if hours in performer:
            print(f"Singer {performer[hours]} is performing...")
            singer_found = True
            break
    if not singer_found:
        print("NO PERFORMANCE RIGHT NOW")

def start():
    print("========== STAGE MANAGEMENT ==========")
    print()
    print("1. View Stage Information")
    print("2. Update Stage Information")
    print("3. View Performance Schedule")
    print("4. Check Stage Attendance")
    print("T. Check Running Time & Performing Singer")
    print()
    print("0. Exit")
    print()
    print("======================================")
    return input("Select your option: ").strip().upper()

def view_stage_info(stage_list):
    count_stage = 0
    print("\n------------LIST OF STAGE-----------\n")
    for stage in stage_list:
        count_stage += 1
        print(f"------STAGE #{count_stage} ------")
        for key, value in stage.items():
            print(f"{key}: {value}")
        print("---------------------------------")


def input_update_stage():
    print("========== UPDATE STAGE ==========")
    print()
    print("1. Add stage")
    print("2. Remove stage")
    print("0. Exit")
    print()
    print("======================================")
    return input("Select your option: ").strip().upper()
def update_stage (stage_list):
    choice = input_update_stage()
    while True:
        if choice == "1":
            print("----- ENTER STAGE INFORMATION -----")
            name_add = input("Stage Name: ").strip()
            capacity_add = input("Capacity: ").strip()
            location_add = input("Location: ").strip()
            add_stage(stage_list, name_add, capacity_add, location_add)
            print("----- Add stage successfully ! ------")
            break
        elif choice == "2":
            view_stage_info(stage_list)
            print("----- ENTER STAGE NAME TO REMOVE -----")
            name_rm = input("Name to remove: ").strip().lower()
            remove_stage(stage_list, name_rm)
            print("----- Remove stage successfully ! ------")
            view_stage_info(stage_list)
            break
        elif choice == "0":
            break
        
def add_stage(stage_list, name, capacity, location):
    new_stage = {"Stage Name": name, "Capacity": capacity, "Location": location}
    stage_list.append(new_stage)
def remove_stage(stage_list, name):
    for stage in stage_list[:]:
        if stage["Stage Name"].lower() == name:
            stage_list.remove(stage)

def view_perfom_schedule():
    print("\n------------SCHEDULE-----------\n")
    with open("singer.txt", "r") as file:
        schedule = file.read()
    print(schedule)
    print("\n-------------------------------\n")
    
def get_perform_dict ():

    performer = {}
    with open ("scan_singer.txt") as file:
        for line in file:
            ( key , val ) = line.split()
            performer[int(key)] = val
    return performer

def stage_management(performers):
    while True:
            choice = start()
            
            # Delay 1s before execute function
            if choice in {"T", "1", "2", "3"}:
                time.sleep(1)
            
            if choice == "T":
                #performers = get_perform_dict()
                check_timer(performers)
                
            elif choice == "1":
                view_stage_info(stage_list)
            elif choice == "2":
                update_stage(stage_list)
            
            elif choice == "3":
                view_perfom_schedule()
            
            #elif choice == "4":
            
                
            elif choice == "0":
                break
            else:
                print("\nInvalid option. Please try again.\n")
    
# ----------------------------- THUY ----------------------------------------------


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
    seat = input(("                Input Your Comfort Seat: ")).upper()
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


                change = cash - price

                print("\nPAYMENT SUCCESSFUL!")
                print("CASH RECEIVED: $", cash)
                print("TOTAL PRICE: $", price)
                print("YOUR CHANGE: $", change)

                payment_method = "CASH"
                payment_status = "PAID"
            
            elif payment == "2":

                card_number = input("ENTER 8-DIGIT CARD NUMBER: ")

                if not card_number.isdigit() or len(card_number) != 8:
                    print("INVALID CARD NUMBER!")
                    print("RETURNING TO MAIN MENU...")
                    time.sleep(2)
                    

                card_name = input("ENTER NAME ON CARD: ").strip().upper()

                if card_name.upper() != name.strip().upper():
                    print("CARDHOLDER NAME DOES NOT MATCH TICKET NAME!")
                    print("PAYMENT FAILED.")
                    time.sleep(2)
                    

                payment_method = "CARD"
                payment_status = "PAID"

            else:
                print("INVALID PAYMENT METHOD!")
                
                    
        elif confirm == "N":
            print("SEAT SELECTION CANCELLED.")
        else:
            print("INVALID CONFIRMATION.")
    else:
        print("INVALID SEAT! PLEASE SELECT A SEAT FROM THE SEAT MAP.")
            
def performer_management():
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
                    print("\n--- CURRENT LINEUP DETAILS ---")
    
                    for i, p in enumerate(performers, 1):
                        print(f"\n{i}. ARTIST: {p['name']}")
                        print(f"   SONGS : {p['songs']}")
                        print(f"   FEE   : ${p['fee']}")
                        print(f"   TIME  : {p['time']}")
                        print("-" * 40)
    
                    time.sleep(2)
    
def staff(performers):
    print("\n========== STAFF LOGIN ==========")

    password = input("ENTER STAFF PASSWORD: ")

    if password == "tton-dangcaps1tg":
        print("\nACCESS GRANTED!")
        print("WELCOME TO STAFF MANAGEMENT SYSTEM")
    while True:
        print("""
                =============== STAFF ===================
                1 - STAGE MANAGER
                2 - PERFORMER MANAGER
                0 - RETURN TO MAIN MENU
                ==========================================
                """)
        staff_choice = input("SELECT STAFF OPTION: ")
        
        if staff_choice == "1":
            stage_management(performers)
        if staff_choice == "2":
            performer_management()
        if staff_choice == "0":
            break
        

                    
def main(performers):
    while True:
        main_menu()
        choice = input("ENTER NUMBER TO SELECT AN OPTION: ")
        if choice == "1":
            check_ticket()
        elif choice == "2":
            get_ticket()
        elif choice == "3":
            staff(performers)  
        elif choice == "0":
            break
        
if __name__ == "__main__":
    main(performers)