import logging

DRINK_MENU = {
    "P1": {
        "name": "Phin Sữa Đá",
        "price": 35000
    },
    "F1": {
        "name": "Freeze Trà Xanh",
        "price": 55000
    },
    "T1": {
        "name": "Trà Sen Vàng",
        "price": 45000
    }
}

current_order = []


class ItemNotFoundError(Exception):
    """Raised when drink code does not exist."""


class InvalidQuantityError(Exception):
    """Raised when quantity <= 0."""


def view_menu():
    """Display drink menu."""
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, info in DRINK_MENU.items():
        print(
            f"[{code}] - "
            f"{info['name']} - "
            f"{info['price']:,} VNĐ"
        )


def add_to_order(
    drink_code=None,
    quantity=None,
    order_list=None
):
    """
    Add drink into order list.
    Used both for CLI and unit test.
    """

    if order_list is None:
        order_list = current_order

    try:
        if drink_code is None:
            print("\n--- THÊM MÓN VÀO GIỎ ---")
            drink_code = input(
                "Nhập mã đồ uống: "
            ).strip().upper()

        else:
            drink_code = drink_code.strip().upper()

        if drink_code not in DRINK_MENU:
            raise ItemNotFoundError

        if quantity is None:
            quantity = int(
                input("Nhập số lượng: ")
            )
        else:
            quantity = int(quantity)

        if quantity <= 0:
            raise InvalidQuantityError

        order_list.append(
            {
                "code": drink_code,
                "quantity": quantity
            }
        )

        logging.info(
            f"Added {quantity} of "
            f"{drink_code} to order"
        )

        print(
            f"Đã thêm {quantity} x "
            f"{DRINK_MENU[drink_code]['name']} "
            f"vào giỏ hàng."
        )

    except ValueError:
        print(
            "Vui lòng nhập số lượng "
            "là một số nguyên!"
        )

        logging.error(
            "ValueError - Invalid quantity input"
        )

    except ItemNotFoundError:
        print(
            "Mã đồ uống không hợp lệ, "
            "vui lòng kiểm tra lại thực đơn!"
        )

        logging.warning(
            f"ItemNotFoundError - Code: "
            f"{drink_code}"
        )

    except InvalidQuantityError:
        logging.warning(
            f"InvalidQuantityError - "
            f"Quantity: {quantity}"
        )

        print("Số lượng phải lớn hơn 0!")

        raise


def calculate_total(order_list):
    """Calculate total amount."""

    total = 0

    for item in order_list:
        code = item["code"]
        quantity = item["quantity"]

        total += (
            DRINK_MENU[code]["price"]
            * quantity
        )

    return total


def view_order():
    """Display current order."""

    if not current_order:
        print(
            "Giỏ hàng trống, "
            "vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(
        "Mã SP | Tên đồ uống          "
        "| Đơn giá | Số lượng | Thành tiền"
    )

    print("-" * 70)

    for item in current_order:
        code = item["code"]
        quantity = item["quantity"]

        name = DRINK_MENU[code]["name"]
        price = DRINK_MENU[code]["price"]

        subtotal = price * quantity

        print(
            f"{code:<5} | "
            f"{name:<20} | "
            f"{price:>7,} | "
            f"{quantity:^8} | "
            f"{subtotal:>10,} VNĐ"
        )

    print("-" * 70)

    total = calculate_total(current_order)

    print(
        f"Tổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )