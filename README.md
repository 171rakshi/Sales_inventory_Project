# Sales_inventory_Project

## Project Overview

Sales Order & Inventory Lite is a backend system built using **Django** and **Django REST Framework**.
The system allows administrators to manage products, dealers, and inventory, while dealers can place orders for products.

The application automatically validates stock availability, manages order status, and updates inventory when orders are confirmed.

This project was developed as part of the **Vikmo Fresher Developer Assignment**.

---

# Features

### Product Management

* Create, update, delete products
* Unique SKU for each product
* View all products with stock information

### Dealer Management

* Register dealers
* View dealer details
* Track dealer orders

### Inventory Management

* Track stock quantity for each product
* Automatic stock deduction on order confirmation
* Manual stock adjustment for admin

### Order Management

* Create draft orders
* Add multiple items to orders
* Automatic total calculation
* Confirm orders with stock validation
* Mark orders as delivered

### Business Logic

* Prevent ordering more items than available stock
* Stock deducted only when order is confirmed
* Order status workflow

Draft → Confirmed → Delivered

---

# Tech Stack

* Python 3
* Django 4
* Django REST Framework
* SQLite
* Postman (API testing)

---

# Project Structure

```
vikmo_inventory_project/
│
├── README.md
├── requirements.txt
├── manage.py
│
├── vikmo_project/
│   ├── settings.py
│   ├── urls.py
│
├── core/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
```

---

# Database Models

## Product

Stores product catalog information.

Fields

* id
* name
* sku (unique)
* price
* created_at
* updated_at

## Inventory

Tracks stock for each product.

Fields

* product
* quantity

## Dealer

Stores dealer information.

Fields

* name
* email
* phone
* address

## Order

Stores dealer orders.

Fields

* order_number
* dealer
* status
* total_amount
* created_at

## OrderItem

Stores items in an order.

Fields

* order
* product
* quantity
* unit_price
* line_total

---

# API Endpoints

## Products

| Method | Endpoint            | Description    |
| ------ | ------------------- | -------------- |
| GET    | /api/products/      | List products  |
| POST   | /api/products/      | Create product |
| GET    | /api/products/{id}/ | Get product    |
| PUT    | /api/products/{id}/ | Update product |
| DELETE | /api/products/{id}/ | Delete product |

---

## Dealers

| Method | Endpoint           | Description    |
| ------ | ------------------ | -------------- |
| GET    | /api/dealers/      | List dealers   |
| POST   | /api/dealers/      | Create dealer  |
| GET    | /api/dealers/{id}/ | Dealer details |
| PUT    | /api/dealers/{id}/ | Update dealer  |

---

## Orders

| Method | Endpoint                  | Description          |
| ------ | ------------------------- | -------------------- |
| GET    | /api/orders/              | List orders          |
| POST   | /api/orders/              | Create draft order   |
| GET    | /api/orders/{id}/         | Get order details    |
| PUT    | /api/orders/{id}/         | Update draft order   |
| POST   | /api/orders/{id}/confirm/ | Confirm order        |
| POST   | /api/orders/{id}/deliver/ | Mark order delivered |

---

## Inventory

| Method | Endpoint                     | Description    |
| ------ | ---------------------------- | -------------- |
| GET    | /api/inventory/              | View inventory |
| PUT    | /api/inventory/{product_id}/ | Update stock   |

---

# Setup Instructions

## 1 Clone the Repository

```
git clone https://github.com/yourusername/vikmo-sales-inventory.git
cd vikmo-sales-inventory
```

---

## 2 Create Virtual Environment

```
python -m venv venv
```

Activate environment

Windows

```
venv\Scripts\activate
```

Mac/Linux

```
source venv/bin/activate
```

---

## 3 Install Dependencies

```
pip install -r requirements.txt
```

---

## 4 Run Migrations

```
python manage.py makemigrations
python manage.py migrate
```

---

## 5 Run Server

```
python manage.py runserver
```

Server runs at

```
http://127.0.0.1:8000/
```

---

# Example API Request

Create Product

POST `/api/products/`

Request

```
{
"name": "Brake Pad",
"sku": "BP001",
"price": 500
}
```

Response

```
{
"id": 1,
"name": "Brake Pad",
"sku": "BP001",
"price": 500
}
```

---

# Testing

APIs were tested using:

* Postman
* Django REST Framework Browsable API

---

# Assumptions

* Each product has one inventory record
* Orders follow status flow

Draft → Confirmed → Delivered

* Price stored in OrderItem to maintain order history

---

# Future Improvements

* Authentication and user roles
* React frontend
* Order reports
* Unit tests
* Docker deployment

---

# Author

Rakshitha E
