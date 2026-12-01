"""
ONLINE FOOD ORDERING AND RESTAURANT MANAGEMENT SYSTEM
Single-file Python 3 console application.

Run:
    python restaurant_management.py

No external packages or database are required.
Data is stored in memory and resets when the program exits.

Project settings based on the activity sheet:
- 10% discount when subtotal is strictly greater than Rs. 250
- Delivery charge applies only to delivery orders
- Delivery charge is configurable below (default demonstration value: Rs. 40)
"""

from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from enum import Enum
from typing import Dict, List, Optional


# ----------------------------- CONFIGURATION -----------------------------

DISCOUNT_RATE = Decimal("0.10")
DISCOUNT_THRESHOLD = Decimal("250.00")
DELIVERY_CHARGE = Decimal("40.00")  # Assumption: activity sheet does not specify an amount.

MONEY = Decimal("0.01")


def money(value: Decimal) -> Decimal:
    """Round money to two decimal places."""
    return value.quantize(MONEY, rounding=ROUND_HALF_UP)


def format_rupees(value: Decimal) -> str:
    return "Rs. " + format(money(value), ".2f")


# ----------------------------- ENUMERATIONS ------------------------------

class OrderType(Enum):
    DINE_IN = "Dine-in"
    TAKEAWAY = "Takeaway"
    DELIVERY = "Delivery"


class OrderStatus(Enum):
    PLACED = "Placed"
    PREPARING = "Preparing"
    READY = "Ready"
    DELIVERED = "Delivered"
    CANCELLED = "Cancelled"


# ----------------------------- DATA CLASSES ------------------------------

@dataclass
class MenuItem:
    item_id: int
    name: str
    category: str
    price: Decimal
    available: bool = True
    preparation_minutes: int = 10

    def __str__(self):
        availability = "Available" if self.available else "Unavailable"
        return (
            f"{self.item_id:<6} {self.name:<22} {self.category:<14} "
            f"{format_rupees(self.price):>12}  {availability}"
        )


@dataclass
class OrderItem:
    menu_item: MenuItem
    quantity: int

    @property
    def line_total(self) -> Decimal:
        return money(self.menu_item.price * self.quantity)


@dataclass
class Customer:
    customer_id: int
    name: str
    phone: str = ""
    order_ids: List[str] = field(default_factory=list)


# ----------------------------- ORDER CLASSES -----------------------------

class Order:
    """Base order class. DineInOrder, TakeawayOrder and DeliveryOrder inherit it."""

    def __init__(self, order_id: str, customer: Customer):
        self.order_id = order_id
        self.customer = customer
        self.items: Dict[int, OrderItem] = {}
        self.status = OrderStatus.PLACED

    @property
    def order_type(self) -> OrderType:
        raise NotImplementedError

    def add_item(self, menu_item: MenuItem, quantity: int):
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")
        if not menu_item.available:
            raise ValueError(f"{menu_item.name} is currently unavailable.")

        if menu_item.item_id in self.items:
            self.items[menu_item.item_id].quantity += quantity
        else:
            self.items[menu_item.item_id] = OrderItem(menu_item, quantity)

    def update_quantity(self, item_id: int, quantity: int):
        if item_id not in self.items:
            raise ValueError("That item is not present in this order.")
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")
        self.items[item_id].quantity = quantity

    def remove_item(self, item_id: int):
        if item_id not in self.items:
            raise ValueError("That item is not present in this order.")
        del self.items[item_id]

    def calculate_subtotal(self) -> Decimal:
        return money(sum((item.line_total for item in self.items.values()), Decimal("0")))

    def calculate_discount(self) -> Decimal:
        subtotal = self.calculate_subtotal()
        if subtotal > DISCOUNT_THRESHOLD:
            return money(subtotal * DISCOUNT_RATE)
        return Decimal("0.00")

    def delivery_fee(self) -> Decimal:
        return Decimal("0.00")

    def calculate_final_bill(self) -> Decimal:
        return money(self.calculate_subtotal() - self.calculate_discount() + self.delivery_fee())

    def estimated_preparation_time(self) -> int:
        if not self.items:
            return 0
        # A simple estimate: the longest preparation time among ordered items.
        return max(item.menu_item.preparation_minutes for item in self.items.values())

    def update_status(self, new_status: OrderStatus):
        allowed = {
            OrderStatus.PLACED: {OrderStatus.PREPARING, OrderStatus.CANCELLED},
            OrderStatus.PREPARING: {OrderStatus.READY, OrderStatus.CANCELLED},
            OrderStatus.READY: {OrderStatus.DELIVERED, OrderStatus.CANCELLED},
            OrderStatus.DELIVERED: set(),
            OrderStatus.CANCELLED: set(),
        }
        if new_status not in allowed[self.status]:
            raise ValueError(
                f"Invalid status change: {self.status.value} -> {new_status.value}."
            )
        self.status = new_status

    def print_receipt(self):
        print("\n" + "=" * 64)
        print("                 FOODHUB - ORDER RECEIPT")
        print("=" * 64)
        print(f"Order ID     : {self.order_id}")
        print(f"Customer     : {self.customer.name}")
        print(f"Order type   : {self.order_type.value}")
        print(f"Status       : {self.status.value}")
        print("-" * 64)
        print(f"{'Item':<25}{'Qty':>6}{'Unit price':>15}{'Total':>15}")
        print("-" * 64)
        for order_item in self.items.values():
            item = order_item.menu_item
            print(
                f"{item.name:<25}{order_item.quantity:>6}"
                f"{format_rupees(item.price):>15}"
                f"{format_rupees(order_item.line_total):>15}"
            )
        print("-" * 64)
        print(f"{'Subtotal':>45}{format_rupees(self.calculate_subtotal()):>15}")
        print(f"{'Discount':>45}{('- ' + format_rupees(self.calculate_discount())):>15}")
        print(f"{'Delivery charge':>45}{format_rupees(self.delivery_fee()):>15}")
        print("-" * 64)
        print(f"{'AMOUNT PAYABLE':>45}{format_rupees(self.calculate_final_bill()):>15}")
        print(f"Estimated preparation time: {self.estimated_preparation_time()} minutes")
        print("=" * 64 + "\n")


class DineInOrder(Order):
    def __init__(self, order_id: str, customer: Customer, table_number: int):
        super().__init__(order_id, customer)
        self.table_number = table_number

    @property
    def order_type(self):
        return OrderType.DINE_IN


class TakeawayOrder(Order):
    @property
    def order_type(self):
        return OrderType.TAKEAWAY


class DeliveryOrder(Order):
    def __init__(self, order_id: str, customer: Customer, address: str):
        super().__init__(order_id, customer)
        self.address = address

    @property
    def order_type(self):
        return OrderType.DELIVERY

    def delivery_fee(self) -> Decimal:
        return DELIVERY_CHARGE


# ----------------------------- RESTAURANT -------------------------------

class Restaurant:
    def __init__(self, name: str):
        self.name = name
        self.menu: Dict[int, MenuItem] = {}
        self.orders: Dict[str, Order] = {}
        self.customers: Dict[int, Customer] = {}
        self.next_item_id = 101
        self.next_customer_id = 1
        self.next_order_number = 301

    def load_sample_menu(self):
        samples = [
            ("Veg Burger", "Fast Food", "120", 10),
            ("Cheese Pizza", "Fast Food", "180", 20),
            ("Juice", "Beverage", "60", 5),
            ("Sandwich", "Snacks", "90", 8),
        ]
        for name, category, price, prep in samples:
            self.add_menu_item(name, category, Decimal(price), True, prep)

    def add_menu_item(self, name: str, category: str, price: Decimal,
                      available: bool = True, prep_minutes: int = 10):
        if not name.strip() or not category.strip():
            raise ValueError("Item name and category cannot be empty.")
        if price <= 0:
            raise ValueError("Price must be greater than zero.")
        if prep_minutes <= 0:
            raise ValueError("Preparation time must be positive.")
        item = MenuItem(
            self.next_item_id, name.strip(), category.strip(),
            money(price), available, prep_minutes
        )
        self.menu[item.item_id] = item
        self.next_item_id += 1
        return item

    def update_menu_item(self, item_id: int, price: Optional[Decimal] = None,
                         available: Optional[bool] = None):
        item = self.menu.get(item_id)
        if item is None:
            raise ValueError("Menu item ID not found.")
        if price is not None:
            if price <= 0:
                raise ValueError("Price must be greater than zero.")
            item.price = money(price)
        if available is not None:
            item.available = available

    def remove_menu_item(self, item_id: int):
        if item_id not in self.menu:
            raise ValueError("Menu item ID not found.")
        del self.menu[item_id]

    def display_menu(self, show_unavailable: bool = True):
        print("\n" + "-" * 75)
        print(f"{self.name.upper()} - FOOD MENU")
        print("-" * 75)
        print(f"{'ID':<6} {'Name':<22} {'Category':<14} {'Price':>12}  Availability")
        print("-" * 75)
        found = False
        for item in self.menu.values():
            if show_unavailable or item.available:
                print(item)
                found = True
        if not found:
            print("No menu items found.")
        print("-" * 75)

    def get_or_create_customer(self, name: str, phone: str = "") -> Customer:
        if not name.strip():
            raise ValueError("Customer name cannot be empty.")
        # Reuse a customer when the same non-empty phone number is provided.
        if phone.strip():
            for customer in self.customers.values():
                if customer.phone == phone.strip():
                    customer.name = name.strip()
                    return customer
        customer = Customer(self.next_customer_id, name.strip(), phone.strip())
        self.customers[customer.customer_id] = customer
        self.next_customer_id += 1
        return customer

    def create_order(self, customer: Customer, order_type: OrderType,
                     extra_detail: str = "") -> Order:
        order_id = f"O{self.next_order_number:04d}"
        if order_type == OrderType.DINE_IN:
            try:
                table_number = int(extra_detail)
            except ValueError:
                raise ValueError("Table number must be a positive integer.")
            if table_number <= 0:
                raise ValueError("Table number must be a positive integer.")
            order = DineInOrder(order_id, customer, table_number)
        elif order_type == OrderType.TAKEAWAY:
            order = TakeawayOrder(order_id, customer)
        else:
            if not extra_detail.strip():
                raise ValueError("Delivery address cannot be empty.")
            order = DeliveryOrder(order_id, customer, extra_detail.strip())

        self.orders[order_id] = order
        customer.order_ids.append(order_id)
        self.next_order_number += 1
        return order

    def get_order(self, order_id: str) -> Order:
        order = self.orders.get(order_id.strip().upper())
        if order is None:
            raise ValueError("Order ID not found.")
        return order

    def display_active_orders(self):
        print("\nACTIVE ORDERS")
        print("-" * 78)
        print(f"{'Order ID':<12}{'Customer':<22}{'Type':<14}{'Status':<16}{'Amount':>14}")
        print("-" * 78)
        active = [
            order for order in self.orders.values()
            if order.status not in (OrderStatus.DELIVERED, OrderStatus.CANCELLED)
        ]
        if not active:
            print("There are no active orders.")
        for order in active:
            print(
                f"{order.order_id:<12}{order.customer.name[:20]:<22}"
                f"{order.order_type.value:<14}{order.status.value:<16}"
                f"{format_rupees(order.calculate_final_bill()):>14}"
            )
        print("-" * 78)

    def display_customer_history(self, customer_id: int):
        customer = self.customers.get(customer_id)
        if customer is None:
            raise ValueError("Customer ID not found.")
        print(f"\nOrder history for {customer.name} (Customer ID: {customer_id})")
        if not customer.order_ids:
            print("No previous orders.")
            return
        for order_id in customer.order_ids:
            order = self.orders[order_id]
            print(
                f"{order.order_id} | {order.order_type.value} | "
                f"{order.status.value} | {format_rupees(order.calculate_final_bill())}"
            )


# ----------------------------- INPUT HELPERS -----------------------------

def read_int(prompt: str, minimum: Optional[int] = None) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if minimum is not None and value < minimum:
                print(f"Please enter an integer greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def read_money(prompt: str, minimum: Decimal = Decimal("0.01")) -> Decimal:
    while True:
        raw = input(prompt).strip()
        try:
            value = money(Decimal(raw))
            if value < minimum:
                print(f"Please enter an amount of at least {format_rupees(minimum)}.")
                continue
            return value
        except (InvalidOperation, ValueError):
            print("Invalid amount. Example: 120 or 120.50")


def read_yes_no(prompt: str) -> bool:
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter y or n.")


# ----------------------------- APPLICATION FUNCTIONS --------------------

def create_new_order(restaurant: Restaurant):
    name = input("Customer name: ").strip()
    phone = input("Phone (optional): ").strip()
    customer = restaurant.get_or_create_customer(name, phone)

    print("\nOrder type:")
    print("1. Dine-in")
    print("2. Takeaway")
    print("3. Delivery")
    choice = read_int("Choose order type: ", 1)
    while choice not in (1, 2, 3):
        print("Choose 1, 2 or 3.")
        choice = read_int("Choose order type: ", 1)

    extra = ""
    if choice == 1:
        extra = str(read_int("Table number: ", 1))
        order_type = OrderType.DINE_IN
    elif choice == 2:
        order_type = OrderType.TAKEAWAY
    else:
        extra = input("Delivery address: ").strip()
        if not extra:
            raise ValueError("Delivery address cannot be empty.")
        order_type = OrderType.DELIVERY

    order = restaurant.create_order(customer, order_type, extra)
    print(f"\nOrder created. Order ID: {order.order_id}")
    restaurant.display_menu(show_unavailable=False)

    while True:
        item_id = read_int("Enter menu item ID (0 to finish): ", 0)
        if item_id == 0:
            break
        item = restaurant.menu.get(item_id)
        if item is None:
            print("Invalid menu item ID.")
            continue
        if not item.available:
            print("That item is unavailable and cannot be ordered.")
            continue
        quantity = read_int("Quantity: ", 1)
        order.add_item(item, quantity)
        print(f"Added {quantity} x {item.name}.")

    if not order.items:
        # Do not keep empty orders.
        del restaurant.orders[order.order_id]
        customer.order_ids.remove(order.order_id)
        raise ValueError("Order cancelled because no items were added.")

    print(f"Order total: {format_rupees(order.calculate_final_bill())}")
    order.print_receipt()


def manage_order_items(restaurant: Restaurant):
    order = restaurant.get_order(input("Enter order ID: "))
    if order.status != OrderStatus.PLACED:
        raise ValueError("Items can only be edited while an order is in Placed status.")
    while True:
        print("\n1. Add item")
        print("2. Update item quantity")
        print("3. Remove item")
        print("4. View receipt")
        print("0. Back")
        choice = read_int("Choose: ", 0)
        if choice == 0:
            break
        elif choice == 1:
            restaurant.display_menu(show_unavailable=False)
            item_id = read_int("Menu item ID: ", 1)
            item = restaurant.menu.get(item_id)
            if item is None:
                print("Menu item not found.")
                continue
            quantity = read_int("Quantity: ", 1)
            order.add_item(item, quantity)
            print("Item added.")
        elif choice == 2:
            item_id = read_int("Menu item ID in order: ", 1)
            quantity = read_int("New quantity: ", 1)
            order.update_quantity(item_id, quantity)
            print("Quantity updated.")
        elif choice == 3:
            item_id = read_int("Menu item ID in order: ", 1)
            order.remove_item(item_id)
            print("Item removed.")
            if not order.items:
                print("Warning: this order has no items. Add an item or cancel the order.")
        elif choice == 4:
            order.print_receipt()
        else:
            print("Invalid choice.")


def menu_management(restaurant: Restaurant):
    while True:
        print("\nMENU MANAGEMENT")
        print("1. View menu")
        print("2. Add menu item")
        print("3. Update price")
        print("4. Change availability")
        print("5. Remove menu item")
        print("0. Back")
        choice = read_int("Choose: ", 0)
        if choice == 0:
            return
        try:
            if choice == 1:
                restaurant.display_menu()
            elif choice == 2:
                name = input("Food name: ").strip()
                category = input("Category: ").strip()
                price = read_money("Price (Rs.): ")
                prep = read_int("Preparation time in minutes: ", 1)
                item = restaurant.add_menu_item(name, category, price, True, prep)
                print(f"Added menu item with ID {item.item_id}.")
            elif choice == 3:
                item_id = read_int("Menu item ID: ", 1)
                price = read_money("New price (Rs.): ")
                restaurant.update_menu_item(item_id, price=price)
                print("Price updated.")
            elif choice == 4:
                item_id = read_int("Menu item ID: ", 1)
                available = read_yes_no("Should this item be available?")
                restaurant.update_menu_item(item_id, available=available)
                print("Availability updated.")
            elif choice == 5:
                item_id = read_int("Menu item ID: ", 1)
                restaurant.remove_menu_item(item_id)
                print("Menu item removed.")
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Error:", error)


def update_order_status(restaurant: Restaurant):
    order = restaurant.get_order(input("Enter order ID: "))
    print(f"Current status: {order.status.value}")
    print("1. Placed")
    print("2. Preparing")
    print("3. Ready")
    print("4. Delivered")
    print("5. Cancelled")
    choices = {
        1: OrderStatus.PLACED,
        2: OrderStatus.PREPARING,
        3: OrderStatus.READY,
        4: OrderStatus.DELIVERED,
        5: OrderStatus.CANCELLED,
    }
    choice = read_int("New status: ", 1)
    if choice not in choices:
        raise ValueError("Invalid status choice.")
    order.update_status(choices[choice])
    print(f"Order status updated to {order.status.value}.")


def search_and_print_receipt(restaurant: Restaurant):
    order = restaurant.get_order(input("Enter order ID: "))
    order.print_receipt()


def show_customers(restaurant: Restaurant):
    if not restaurant.customers:
        print("No customers yet.")
        return
    print("\nCUSTOMERS")
    for customer in restaurant.customers.values():
        print(
            f"ID: {customer.customer_id} | Name: {customer.name} | "
            f"Phone: {customer.phone or '-'}"
        )


# ----------------------------- MAIN PROGRAM ------------------------------

def main():
    restaurant = Restaurant("FoodHub Restaurant")
    restaurant.load_sample_menu()

    print("=" * 64)
    print("       ONLINE FOOD ORDERING AND RESTAURANT MANAGEMENT")
    print("=" * 64)
    print("Sample menu loaded.")
    print(f"Discount: 10% when subtotal is strictly above {format_rupees(DISCOUNT_THRESHOLD)}")
    print(f"Delivery charge demonstration setting: {format_rupees(DELIVERY_CHARGE)}")
    print("Note: The activity sheet does not specify a delivery charge amount.")

    while True:
        print("\nMAIN MENU")
        print("1. View food menu")
        print("2. Manage menu (add/update/remove/availability)")
        print("3. Create new order")
        print("4. Add/update/remove items in an order")
        print("5. Calculate bill / print receipt")
        print("6. Update order status")
        print("7. Display active orders")
        print("8. View customer list")
        print("9. View customer order history")
        print("0. Exit")

        choice = read_int("Enter your choice: ", 0)

        try:
            if choice == 0:
                print("Thank you for using FoodHub. Goodbye!")
                break
            elif choice == 1:
                restaurant.display_menu()
            elif choice == 2:
                menu_management(restaurant)
            elif choice == 3:
                create_new_order(restaurant)
            elif choice == 4:
                manage_order_items(restaurant)
            elif choice == 5:
                search_and_print_receipt(restaurant)
            elif choice == 6:
                update_order_status(restaurant)
            elif choice == 7:
                restaurant.display_active_orders()
            elif choice == 8:
                show_customers(restaurant)
            elif choice == 9:
                show_customers(restaurant)
                customer_id = read_int("Enter customer ID: ", 1)
                restaurant.display_customer_history(customer_id)
            else:
                print("Invalid menu choice. Select a number from 0 to 9.")
        except (ValueError, KeyError) as error:
            print("Operation could not be completed:", error)
        except KeyboardInterrupt:
            print("\nInput interrupted. Returning to main menu.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram terminated.")
