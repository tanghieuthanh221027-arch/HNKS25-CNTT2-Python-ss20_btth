import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]


def find_ticket_index(ticket_id, tickets):
    for index, ticket in enumerate(tickets):
        if ticket["ticket_id"] == ticket_id:
            return index
    return -1


def display_tickets(tickets):
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("\n--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<8}| {'Tên Khách Hàng':<20}| {'Giá Vé':<10}| {'Chỗ Ngồi':<10}| Trạng Thái")
    print("-" * 75)

    try:
        for ticket in tickets:
            seat = ticket["seat"]
            ticket["seat_display"] = f"{seat[0]}-{seat[1]}"
            
            if ticket["status"] == "Cancelled":
                ticket["status_display"] = "Cancelled [ĐÃ HỦY]"
            else:
                ticket["status_display"] = ticket["status"]

            print("{ticket_id:<8}| {buyer_name:<20}| {price:<10}| {seat_display:<10}| {status_display}".format_map(ticket))

    except KeyError as e:
        print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
        logging.error(f"Missing key while displaying ticket: {e}")

    print("-" * 75)

    logging.info("User viewed ticket list.")


def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé: ").strip().upper()

    if find_ticket_index(ticket_id, tickets) != -1:
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
        logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
        return

    buyer_name = input("Nhập tên khách hàng: ").strip()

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

    area = input("Nhập khu vực ghế: ").strip().upper()

    while True:
        try:
            seat_number = int(input("Nhập số ghế: "))

            if seat_number <= 0:
                print("Số ghế phải lớn hơn 0.")
                continue

            break

        except ValueError:
            print("Số ghế phải là số nguyên.")

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (area, seat_number)
    }

    tickets.append(new_ticket)

    print(f"Thành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")

    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")


def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip().upper()
    index = find_ticket_index(ticket_id, tickets)

    if index == -1:
        print(f"Không tìm thấy vé mang mã {ticket_id}.")
        logging.warning(
            f"Change seat failed - Ticket {ticket_id} not found"
        )
        return

    area = input("Nhập khu vực ghế mới: ").strip().upper()

    while True:
        try:
            seat_number = int(input("Nhập số ghế mới: "))
            break

        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    tickets[index]["seat"] = (area, seat_number)

    print(f"Thành công: Đã đổi chỗ vé {ticket_id} sang {area}-{seat_number}.")

    logging.info(f"Seat changed for ticket {ticket_id} to {area}-{seat_number}")


def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip().upper()
    index = find_ticket_index(ticket_id, tickets)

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


def calculate_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")

    revenue = 0
    booked_count = 0
    cancelled_count = 0

    try:
        for ticket in tickets:

            if ticket["status"] == "Booked":
                revenue += ticket["price"]
                booked_count += 1
            else:
                cancelled_count += 1

    except KeyError as e:
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        logging.error(f"Missing key while calculating revenue: {e}")
        revenue = 0

    print(f"Tổng số vé đã đặt: {booked_count}")
    print(f"Tổng số vé đã hủy: {cancelled_count}")
    print(f"Tổng doanh thu hợp lệ: {revenue}")

    logging.info(f"Revenue report generated. Total: {revenue}")


if __name__ == "__main__":
    while True:
        choice = input("""
=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===
1. Xem danh sách vé đã bán
2. Đặt vé mới
3. Đổi chỗ ngồi (Cập nhật vé)
4. Hủy vé
5. Báo cáo doanh thu
6. Thoát chương trình
========================================
Chọn chức năng (1-6): """)

        if not choice.isdigit():
            print("Vui lòng nhập số nguyên.")
            continue

        choice = int(choice)

        if choice == 1:
            display_tickets(ticket_db)

        elif choice == 2:
            book_ticket(ticket_db)

        elif choice == 3:
            change_seat(ticket_db)

        elif choice == 4:
            cancel_ticket(ticket_db)

        elif choice == 5:
            calculate_revenue(ticket_db)

        elif choice == 6:
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
            logging.info("Ticket management system closed.")
            break

        else:
            print("Lựa chọn không hợp lệ.")