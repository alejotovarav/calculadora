def base_price(product: str) -> int:
    match product:
        case "1":
            return 2000
        case "2":
            return 5000
        case "3":
            return 5500
        case _:
            raise ValueError("Unknown product")


def size_factor(size: str) -> float:
    match size.lower():
        case "s":
            return 1.0
        case "m":
            return 1.3
        case "l":
            return 1.6
        case _:
            raise ValueError("Unknown size")


def discount_rate(customer_type: str, subtotal: float) -> float:
    match customer_type.lower():
        case "student":
            return 0.10
        case "vip" if subtotal >= 20000:
            return 0.20
        case "vip":
            return 0.15
        case _:
            return 0.0


def format_price(amount: float) -> str:
    """New small function: formats an amount as a currency string, e.g. $12,500."""
    return f"${amount:,.0f}"


def print_receipt(product: str, size: str, quantity: int, discount_amount: float, total: float):
    """New small function: prints the order summary."""
    print("=== order ===")
    print(f"product  : {product}")
    print(f"size     : {size}")
    print(f"quantity : {quantity}")
    print(f"discount : {format_price(discount_amount)}")
    print(f"total    : {format_price(total)}")


def calculate(product: str, size: str, quantity: int, customer_type: str):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    subtotal = base_price(product) * size_factor(size) * quantity
    discount_amount = subtotal * discount_rate(customer_type, subtotal)
    taxable_base = subtotal - discount_amount
    total = taxable_base  # * (1 + VAT)

    return round(total), discount_amount, taxable_base, subtotal


def main():
    print("coffee calculator")
    print("instructions to order your coffee\n")
    print("=== coffee type ===")
    print("enter 1 for a black coffee (tinto)")
    print("enter 2 for a cappuccino")
    print("enter 3 for a latte\n")
    print("=== coffee size ===")
    print("enter small (s)")
    print("enter medium (m)")
    print("enter large (l)\n")
    print("=== customer type ===")
    print("enter student, vip, or anything else\n")

    # VAT = 0.19
    while True:
        product = input("enter the coffee type: ")
        size = input("enter the size of your order: ")
        customer_type = input("enter the customer type: ")
        quantity = int(input("enter the quantity: "))

        try:
            total, discount_amount, taxable_base, subtotal = calculate(
                product, size, quantity, customer_type
            )
        except ValueError as error:
            print(f"Error: {error}")
            continue

        print_receipt(product, size, quantity, discount_amount, total)

        if input("enter 1 to close the loop (anything else to continue): ") == "1":
            break

