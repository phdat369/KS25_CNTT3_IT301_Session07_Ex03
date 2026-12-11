"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import make_orders, money, add_order, cancel_order, drop_cancelled, merge_duplicates, reverse_in_place


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: "<i>. <mã> | <trạng thái> | <tiền>" từng đơn, rồi "Tổng: <n> đơn"; rỗng in "Chưa có đơn nào."."""
    if len(orders) == 0:
        print("Chưa có đơn nào.")
        return
    for i in range(len(orders)):
        order = orders[i]
        print(
            f"{i + 1}. {order[0]} | {order[1]} | {money(order[2])}"
        )

    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Chức năng 4, menu phụ: 1 bỏ đơn hủy, 2 gộp đơn trùng liền nhau, 3 đảo thứ tự (mới nhất lên đầu)."""
    while True:
        print()
        print("===== DỌN DANH SÁCH ĐƠN =====")
        print("1. Bỏ đơn hủy")
        print("2. Gộp đơn trùng liền nhau")
        print("3. Đảo thứ tự danh sách")
        print("4. Quay lại")
        choice = input("Chọn chức năng: ").strip()
        if choice == "1":
            removed_count = drop_cancelled(orders)
            print(
                f"Đã bỏ {removed_count} đơn hủy. "
                f"Còn {len(orders)} đơn."
            )
        elif choice == "2":
            removed_count = merge_duplicates(orders)
            print(
                f"Đã gộp {removed_count} đơn trùng. "
                f"Còn {len(orders)} đơn."
            )
        elif choice == "3":
            reverse_in_place(orders)
            print("Đã đảo thứ tự danh sách.")
        elif choice == "4":
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()
        if choice == "1":
            show_orders(orders)
        elif choice == "2":
            code = input("Nhập mã đơn: ")
            amount_text = input("Nhập số tiền: ")
            try:
                add_order(orders, code, amount_text)
                print("Đã nhận đơn thành công.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            code = input("Nhập mã đơn cần hủy: ")
            try:
                cancelled_count = cancel_order(orders, code)
                print(f"Đã hủy {cancelled_count} đơn.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            clean_menu(orders)
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")


if __name__ == "__main__":
    main()
