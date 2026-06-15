import logging
from pos_logic import (
    DRINK_MENU,
    current_order,
    add_to_order,
    view_menu,
    view_order,
    calculate_total,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def checkout():
    """Handle checkout process."""
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total = calculate_total(current_order)

    print("\n--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

    choice = input(
        f"Xác nhận thanh toán {total:,} VNĐ? (y/n): "
    ).strip().lower()

    if choice == "y":
        print("Thanh toán thành công.")
        logging.info("Checkout successful")

        current_order.clear()

        print("Giỏ hàng đã được làm trống.")

    elif choice == "n":
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")

    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


def main():
    """Main program loop."""
    while True:
        print("\n========== HIGHLANDS MINI POS ==========")
        print("1. Xem thực đơn")
        print("2. Thêm món vào giỏ")
        print("3. Xem giỏ hàng & Tính tổng tiền")
        print("4. Thanh toán & Xóa giỏ hàng")
        print("5. Thoát ca làm việc")
        print("========================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu()

        elif choice == "2":
            add_to_order()

        elif choice == "3":
            view_order()

        elif choice == "4":
            checkout()

        elif choice == "5":
            logging.info(
                "Cashier logged out. System shutdown."
            )
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            break

        else:
            print("Vui lòng chọn từ 1 đến 5!")


if __name__ == "__main__":
    main()