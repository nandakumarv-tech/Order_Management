# 🍽️ Online Food Ordering and Restaurant Management System

**POD 2 Activity -- Activity 7 \| Team Number: 7**

A Python-based, menu-driven restaurant management application designed
to manage food menus, customer orders, billing, discounts and order
status tracking.

------------------------------------------------------------------------

## 📌 Project Overview

The Online Food Ordering and Restaurant Management System is a
lightweight console application developed in Python 3. It represents the
basic order-management activities of a neighbourhood restaurant that
accepts dine-in, takeaway and delivery orders.

Restaurant staff can manage menu items, create customer orders, modify
quantities, calculate bills, apply eligible discounts, track order
statuses, generate itemized receipts and view active orders.

## 🎯 Objectives

-   Manage food menu details, prices and availability.
-   Create and manage dine-in, takeaway and delivery orders.
-   Add, update and remove ordered items and quantities.
-   Calculate subtotal, eligible discount, delivery charge and final
    bill.
-   Track order status and prevent invalid status transitions.
-   Generate itemized receipts and display active orders.
-   Maintain customer order history.
-   Demonstrate Object-Oriented Programming, collections, validation and
    exception handling.

## 🛠️ Technologies Used

  Technology                    Purpose
  ----------------------------- -----------------------------------
  Python 3                      Programming language
  Object-Oriented Programming   Application architecture
  Dataclasses                   Structured data representation
  Lists and Dictionaries        Data management
  Enum                          Order types and status management
  Decimal                       Monetary calculations

**External dependencies:** None.

## ✨ Features

### 1. Restaurant and Menu Management

-   Display food menu items.
-   Add new menu items.
-   Update food prices.
-   Change item availability.
-   Remove menu items.

### 2. Order Management

-   Create customer orders.
-   Support dine-in, takeaway and delivery.
-   Generate unique order IDs.
-   Add food items to orders.
-   Update item quantities.
-   Remove items from orders.

### 3. Billing and Discounts

-   Calculate item-wise totals and order subtotal.
-   Apply a 10% discount when the subtotal is greater than ₹250.
-   Apply delivery charges only to delivery orders.
-   Calculate the final payable amount.

### 4. Order Status Tracking

The application supports the following order statuses:

`PLACED → PREPARING → READY → DELIVERED`

Orders can also be cancelled from eligible stages. Invalid status
transitions are rejected.

### 5. Receipt Generation

-   Display customer details, order ID and order type.
-   Display item names, quantities and line totals.
-   Display subtotal, discount, delivery charge and final bill.

### 6. Customer Management

-   Maintain customer information.
-   Store customer order history.
-   Display previous orders.

### 7. Bonus Features

-   Estimated food preparation time.
-   Customer order history.
-   Input validation and exception handling.

## 🏗️ Object-Oriented Design

  Class             Responsibility
  ----------------- --------------------------------------
  `Restaurant`      Manages menu, customers and orders
  `MenuItem`        Stores food item information
  `OrderItem`       Stores selected items and quantities
  `Customer`        Maintains customer details
  `Order`           Handles common order operations
  `DineInOrder`     Represents dine-in orders
  `TakeawayOrder`   Represents takeaway orders
  `DeliveryOrder`   Represents delivery orders

### OOP Concepts Implemented

-   **Encapsulation:** Groups data and related operations inside
    classes.
-   **Inheritance:** `DineInOrder`, `TakeawayOrder` and `DeliveryOrder`
    inherit from `Order`.
-   **Polymorphism:** Order subclasses provide their own order type and
    delivery-fee behaviour.
-   **Abstraction:** The base `Order` class defines common order
    behaviour.

## 📂 Project Structure

``` text
RestaurantManagementSystem/
│
├── restaurant_management.py
└── README.md
```

The complete application is implemented in a single Python file.

## ⚙️ Installation and Execution

### Prerequisites

-   Python 3.7 or later
-   Visual Studio Code, IDLE, PyCharm or another Python-compatible
    editor

### Step 1: Clone the repository

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the project directory

``` bash
cd RestaurantManagementSystem
```

### Step 3: Run the application

``` bash
python restaurant_management.py
```

No additional packages or database installation is required.

## 🖥️ Application Menu

``` text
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

**Sample order:**

-   Order type: Takeaway
-   Veg Burger × 2 = ₹240
-   Juice × 1 = ₹60

**Expected billing:**

``` text
Subtotal:            Rs. 300.00
Discount:            Rs. 30.00
Delivery Charge:     Rs. 0.00
AMOUNT PAYABLE:      Rs. 270.00
```

## 📋 Business Rules and Validations

-   Quantity must be a positive integer.
-   Unavailable food items cannot be ordered.
-   Order IDs must be unique.
-   Delivered and cancelled orders cannot return to earlier statuses.
-   Delivery charges apply only to delivery orders.
-   Menu item prices must be positive.
-   Invalid menu, order and customer IDs are rejected.
-   Invalid user inputs are handled with appropriate error messages.

### Billing Rules

  Condition                    Rule
  ---------------------------- -----------------------------------
  Subtotal greater than ₹250   10% discount
  Subtotal equal to ₹250       No discount
  Dine-in                      No delivery charge
  Takeaway                     No delivery charge
  Delivery                     ₹40 demonstration delivery charge

**Note:** The activity sheet does not specify the delivery charge
amount. ₹40 is used as a configurable demonstration value in this
implementation.

## 🧪 Test Cases

  Test Case   Scenario                       Expected Result
  ----------- ------------------------------ -----------------------------
  TC01        Takeaway order subtotal ₹300   ₹30 discount; payable ₹270
  TC02        Order subtotal exactly ₹250    No discount
  TC03        Quantity is zero               Validation error
  TC04        Unavailable food item          Order rejected
  TC05        Delivery order                 Delivery charge applied
  TC06        Invalid status transition      Transition rejected
  TC07        Valid order status sequence    Status updated successfully
  TC08        Invalid menu item ID           Error message displayed

## 👥 Team Members and Responsibilities

**Team Number: 7**

  ------------------------------------------------------------------------------
  Member                  Assigned Role           Area to Explain
  ----------------------- ----------------------- ------------------------------
  Member 1                Project Team Leader /   Problem statement,
                          Requirement Analysis    requirements, overall
                                                  architecture and integration.

  Member 2                Menu Management         `MenuItem` class; add, update,
                                                  remove and availability
                                                  functions.

  Member 3                Order Management        `Restaurant.create_order()`,
                                                  unique order IDs and order
                                                  types.

  Member 4                Order Item Management   `OrderItem` class; add, update
                                                  quantity and remove item.

  Member 5                Billing and Calculation Subtotal, discount threshold,
                                                  delivery fee and final bill.

  Member 6                Order Status Management `OrderStatus` enum,
                                                  `update_status()` and invalid
                                                  transition prevention.

  Member 7                Customer and Receipt    Customer records, order
                          Management              history and itemized receipt.

  Member 8                Testing and             Test cases, validation,
                          Documentation           exception handling and
                                                  documentation.

  **Member 9**            **Application Interface **Main menu, user input,
                          and Navigation**        feature navigation, input
                                                  validation and exit control.**
  ------------------------------------------------------------------------------

*Replace Member 1--Member 9 with the actual team members' names where
required. Each member has a primary responsibility, and all members
should be prepared to explain the complete program.*

## ⚠️ Limitations

-   Application data is stored in memory and resets when the program
    exits.
-   The application uses a console-based interface.
-   No external payment gateway or database is integrated.

## 🚀 Future Enhancements

-   MySQL database integration.
-   Graphical user interface.
-   Online payment integration.
-   Customer login and authentication.
-   Real-time kitchen order dashboard.
-   Persistent order history and sales reports.

## 🏁 Conclusion

The Online Food Ordering and Restaurant Management System demonstrates
the practical implementation of Object-Oriented Programming concepts in
Python. It provides essential restaurant management functionalities,
including menu management, order processing, billing, discount
calculation, order tracking, customer history and receipt generation.

The project demonstrates the use of classes, constructors, inheritance,
polymorphism, collections, conditions, loops, modular methods and
exception handling.

------------------------------------------------------------------------

**Developed by Team 7 \| POD 2 Activity -- Activity 7**

**Department:** Information Science and Engineering (ISE)
