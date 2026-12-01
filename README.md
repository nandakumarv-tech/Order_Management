# 🍽️ Online Food Ordering and Restaurant Management System

**POD 2 Activity – Activity 7 | Team Number: 7**

A Python-based, menu-driven restaurant management application designed to manage food menus, customer orders, billing, discounts and order status tracking.

---

## 📌 Project Overview

The Online Food Ordering and Restaurant Management System is developed to simplify the daily order-management activities of a neighbourhood restaurant.

The application supports three types of orders:
- Dine-in
- Takeaway
- Delivery

Restaurant staff can manage food menu items, create customer orders, modify quantities, calculate bills, apply eligible discounts, track order statuses and generate itemized receipts.

## 🎯 Objectives

- Develop a restaurant management application using Object-Oriented Programming.
- Maintain food menu details, prices and availability.
- Create and manage customer orders.
- Calculate subtotal, discounts, delivery charges and final bills.
- Track order status and prevent invalid status transitions.
- Generate itemized receipts.
- Maintain customer order history.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Programming language |
| Object-Oriented Programming | Application architecture |
| Dataclasses | Structured data representation |
| Lists and Dictionaries | Data management |
| Enum | Order types and status management |
| Decimal | Accurate monetary calculations |

**External dependencies:** None.

## ✨ Features

### 1. Restaurant and Menu Management
- Display available food items.
- Add new menu items.
- Update food prices.
- Change item availability.
- Remove menu items.

### 2. Order Management
- Create new customer orders.
- Support dine-in, takeaway and delivery.
- Generate unique order IDs.
- Add food items to orders.
- Update item quantities.
- Remove items from orders.

### 3. Billing and Discounts
- Calculate item-wise totals.
- Calculate order subtotal.
- Apply a 10% discount for orders above ₹250.
- Apply delivery charges only to delivery orders.
- Calculate the final payable amount.

### 4. Order Status Tracking

The application supports the following order statuses:

`PLACED → PREPARING → READY → DELIVERED`

Orders can also be cancelled from eligible stages. Invalid status transitions are rejected.

### 5. Receipt Generation
- Display customer details.
- Display order ID and order type.
- Display item names and quantities.
- Display subtotal and discount.
- Display delivery charge and final bill.

### 6. Customer Management
- Maintain customer information.
- Store customer order history.
- Display previous orders.

### 7. Bonus Features
- Estimated food preparation time.
- Customer order history.
- Input validation and exception handling.

## 🏗️ Object-Oriented Design

The application uses the following classes:

| Class | Responsibility |
|---|---|
| Restaurant | Manages menu, customers and orders |
| MenuItem | Stores food item information |
| OrderItem | Stores selected items and quantities |
| Customer | Maintains customer details |
| Order | Handles common order operations |
| DineInOrder | Manages dine-in orders |
| TakeawayOrder | Manages takeaway orders |
| DeliveryOrder | Manages delivery orders |

### OOP Concepts Implemented

- **Encapsulation:** Organizing data and operations within classes.
- **Inheritance:** DineInOrder, TakeawayOrder and DeliveryOrder inherit from Order.
- **Polymorphism:** Order subclasses implement their own order type and delivery behaviour.
- **Abstraction:** Common order operations are defined in the base Order class.

## 📂 Project Structure

```text
RestaurantManagementSystem/
│
├── restaurant_management.py
│
└── README.md
```

The complete application is implemented in a single Python file.

## ⚙️ Installation and Execution

### Prerequisites

- Python 3.7 or later
- Visual Studio Code or any Python-compatible IDE

### Step 1: Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the project directory

```bash
cd RestaurantManagementSystem
```

### Step 3: Run the application

```bash
python restaurant_management.py
```

No additional packages or database installation is required.

## 🖥️ Application Menu

```text
       ONLINE FOOD ORDERING AND RESTAURANT MANAGEMENT

MAIN MENU

1. View food menu
2. Manage menu (add/update/remove/availability)
3. Create new order
4. Add/update/remove items in an order
5. Calculate bill / print receipt
6. Update order status
7. Display active orders
8. View customer list
9. View customer order history
0. Exit

Enter your choice:
```

## 🧮 Sample Input and Expected Output

**Sample Input**

```text
Order Type: Takeaway

Veg Burger x 2 = Rs. 240
Juice x 1      = Rs. 60

Discount: 10%
```

**Expected Output**

```text
Order ID: O0301

Veg Burger x 2       Rs. 240.00
Juice x 1            Rs. 60.00

Subtotal:            Rs. 300.00
Discount:            Rs. 30.00
Delivery Charge:     Rs. 0.00

AMOUNT PAYABLE:      Rs. 270.00
```

## 📋 Business Rules and Validations

- Quantity must be a positive integer.
- Unavailable food items cannot be ordered.
- Order IDs must be unique.
- Completed and cancelled orders cannot return to earlier statuses.
- Delivery charges apply only to delivery orders.
- Menu item prices must be positive.
- Invalid menu and order IDs are rejected.
- Invalid user inputs are handled with appropriate error messages.

### Billing Rules

| Condition | Rule |
|---|---|
| Subtotal above ₹250 | 10% discount |
| Subtotal equal to ₹250 | No discount |
| Dine-in | No delivery charge |
| Takeaway | No delivery charge |
| Delivery | ₹40 demonstration delivery charge |

**Note:** The activity sheet does not specify the delivery charge amount. ₹40 is used as a configurable demonstration value in this implementation.

## 🧪 Test Cases

| Test Case | Scenario | Expected Result |
|---|---|---|
| TC01 | Order subtotal ₹300 | ₹30 discount |
| TC02 | Order subtotal ₹250 | No discount |
| TC03 | Quantity is zero | Validation error |
| TC04 | Unavailable food item | Order rejected |
| TC05 | Delivery order | Delivery charge applied |
| TC06 | Invalid status transition | Transition rejected |
| TC07 | Valid order status sequence | Status updated successfully |
| TC08 | Invalid menu item ID | Error message displayed |

## 👥 Team Members and Responsibilities

**Team Number: 7**

| Member | Responsibility |
|---|---|
| Member 1 | Project Team Leader and Requirement Analysis |
| Member 2 | Menu Management |
| Member 3 | Order Management |
| Member 4 | Order Item Management |
| Member 5 | Billing and Calculation |
| Member 6 | Order Status Management |
| Member 7 | Customer and Receipt Management |
| Member 8 | Testing and Documentation |

*Replace the member labels with the actual team members' names if required.*

## ⚠️ Limitations

- Application data is stored in memory.
- Data resets when the program exits.
- The application uses a console-based interface.
- No external payment gateway or database is integrated.

## 🚀 Future Enhancements

- MySQL database integration.
- Graphical user interface.
- Online payment integration.
- Customer login and authentication.
- Real-time kitchen order dashboard.
- Persistent order history and sales reports.

## 🏁 Conclusion

The Online Food Ordering and Restaurant Management System demonstrates the practical implementation of Object-Oriented Programming concepts in Python.

It provides essential restaurant management functionalities, including menu management, order processing, billing, discount calculation, order tracking, customer history and receipt generation.

The project demonstrates the use of classes, constructors, inheritance, polymorphism, collections, conditions, loops, modular methods and exception handling.

---

**Developed by Team 7 | POD 2 Activity – Activity 7**

**Department:** Information Science and Engineering (ISE)
