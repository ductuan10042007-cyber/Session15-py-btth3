available_seats = 50
flight_revenue = 0
BASE_PRICE = 2000

def calculate_ticket_price(quantity, seat_type):
    if seat_type == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = quantity * ticket_price
    service_fee = subtotal * 0.05
    total = subtotal + service_fee

    return total

def book_ticket():
    global available_seats
    global flight_revenue

    print("\n--- ĐẶT VÉ MÁY BAY ---")

    quantity = input("Nhập số lượng vé: ")

    if not quantity.isdigit():
        print("Số lượng phải là số!")
        return

    quantity = int(quantity)

    if quantity <= 0:
        print("Số lượng phải lớn hơn 0!")
        return

    print("1. Economy")
    print("2. Business")

    seat_type = input("Chọn hạng vé: ")

    if not seat_type.isdigit():
        print("Hạng vé không hợp lệ!")
        return

    seat_type = int(seat_type)

    if seat_type not in [1, 2]:
        print("Chỉ được chọn 1 hoặc 2!")
        return

    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống!")
        return

    total = calculate_ticket_price(quantity, seat_type)

    if seat_type == 1:
        seat_name = "Economy"
    else:
        seat_name = "Business"

    available_seats -= quantity
    flight_revenue += total

    print("\n--- HÓA ĐƠN ĐẶT VÉ ---")
    print("Số lượng:", quantity)
    print("Hạng vé:", seat_name)
    print("Tổng tiền:", total)
    print("Đặt vé thành công!")
    print("Số ghế còn lại:", available_seats)

def cancel_ticket():
    global available_seats
    global flight_revenue

    print("\n--- HỦY VÉ & HOÀN TIỀN ---")

    quantity = input("Nhập số vé muốn hủy: ")

    if not quantity.isdigit():
        print("Số lượng phải là số!")
        return

    quantity = int(quantity)

    if quantity <= 0:
        print("Số lượng phải lớn hơn 0!")
        return

    refund = quantity * BASE_PRICE * 0.8

    available_seats += quantity
    flight_revenue -= refund

    print("Hủy vé thành công!")
    print("Số tiền hoàn lại:", refund)
    print("Ghế trống hiện tại:", available_seats)

def view_flight_status():
    booked_seats = 50 - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print("Số ghế ban đầu: 50")
    print("Ghế đã đặt:", booked_seats)
    print("Ghế trống:", available_seats)
    print("Tổng doanh thu hiện tại:", flight_revenue)

def main():
    while True:
        print("\n========== SKYBOOKING SYSTEM ==========")
        print("Chuyến bay: VN2026")
        print("Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            book_ticket()

        elif choice == "2":
            cancel_ticket()

        elif choice == "3":
            view_flight_status()

        elif choice == "4":
            print("Đóng hệ thống thành công!")
            break

        else:
            print("Lựa chọn không hợp lệ!")

main()