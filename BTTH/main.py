import logging

logging.basicConfig(
    filename="arena_tickets.log",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1),
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5),
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2),
    },
]


def find_ticket(tickets, ticket_id):
    for i in range(len(tickets)):
        if tickets[i]["ticket_id"] == ticket_id:
            return i
    return -1


def calculate_total_revenue(ticket_list):
    total = 0.0

    for ticket in ticket_list:
        if ticket["status"] == "Booked":
            total += ticket["price"]

    return total


def display_tickets(tickets):

    logging.info("User viewed ticket list.")

    if len(tickets) == 0:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("\n--- DANH SÁCH VÉ ---")

    for ticket in tickets:
        try:
            seat = ticket["seat"]

            status = ticket["status"]

            if status == "Cancelled":
                status += " [ĐÃ HỦY]"

            print(
                ticket["ticket_id"],
                ticket["buyer_name"],
                ticket["price"],
                f"{seat[0]}-{seat[1]}",
                status,
            )

        except KeyError as e:
            print("Lỗi: Một vé đang bị thiếu dữ liệu.")

            logging.error(f"Missing key while displaying ticket: {e}")


def book_ticket(tickets):

    print("\n--- ĐẶT VÉ MỚI ---")

    ticket_id = input("Nhập mã vé: ").upper().strip()

    if find_ticket(tickets, ticket_id) != -1:
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")

        logging.warning(f"Duplicate ticket ID entered: {ticket_id}")

        return

    buyer_name = input("Nhập tên khách hàng: ")

    while True:
        try:
            price = float(input("Nhập giá vé: "))

            if price <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue

            break

        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")

            logging.warning("Invalid price input while booking ticket")

    seat_row = input("Nhập khu vực ghế: ").upper().strip()

    while True:
        try:
            seat_number = int(input("Nhập số ghế: "))

            break

        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (seat_row, seat_number),
    }

    tickets.append(new_ticket)

    print(f"Thành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")

    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")


def change_seat(tickets):

    print("\n--- ĐỔI CHỖ NGỒI ---")

    ticket_id = input("Nhập mã vé cần đổi chỗ: ").upper().strip()

    index = find_ticket(tickets, ticket_id)

    if index == -1:
        print(f"Không tìm thấy vé mang mã {ticket_id}.")

        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")

        return

    new_row = input("Nhập khu vực ghế mới: ").upper().strip()

    while True:
        try:
            new_number = int(input("Nhập số ghế mới: "))

            break

        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    tickets[index]["seat"] = (new_row, new_number)

    print(
        f"Thành công: Đã đổi chỗ vé {ticket_id} sang {new_row}-{new_number}."
    )

    logging.info(
        f"Seat changed for ticket {ticket_id} to {new_row}-{new_number}"
    )


def cancel_ticket(tickets):

    print("\n--- HỦY VÉ ---")

    ticket_id = input("Nhập mã vé cần hủy: ").upper().strip()

    index = find_ticket(tickets, ticket_id)

    if index == -1:
        print(f"Không tìm thấy vé mang mã {ticket_id}.")

        logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")

        return

    if tickets[index]["status"] == "Cancelled":
        print(f"Vé {ticket_id} đã ở trạng thái Cancelled trước đó.")

        return

    tickets[index]["status"] = "Cancelled"

    print(f"Thành công: Vé {ticket_id} đã được hủy.")

    logging.warning(f"Ticket {ticket_id} has been cancelled.")
