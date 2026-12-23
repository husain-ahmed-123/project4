# Device Hub

## Overview

This repository contains the Python, Django and Postgres backend for **Device Hub**, an online shop for devices. Customers browse products, add them to a cart and place orders. The business owner manages products and orders.

## Technologies Used

- Python 3
- Django
- PostgreSQL
- Pillow (product image uploads)
- HTML (Django templates) and CSS

## Features

- User registration (every new account is a customer)
- User login and logout
- Authentication middleware and session-based login
- Two roles: **customer** and **business owner** (`is_staff`)
- CRUD pages for products (public browsing, owner-only create, edit and delete)
- Product image uploads
- Shopping cart: add products, and quantities merge automatically
- Checkout: turns the cart into an order, saves the price at purchase time, reduces stock and empties the cart
- Stock check at checkout
- Customers see only their own carts and orders, and the owner sees all of them
- Owner can update order status (pending, paid, shipped, delivered, cancelled)

## Getting Started

### Prerequisites

Install:

- Python 3
- PostgreSQL

Create an empty Postgres database before you start:

```bash
createdb project4
```

## Installation

### 1. Clone the repository

```bash
git clone BACKEND_REPOSITORY_URL
cd BACKEND_REPOSITORY_NAME
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the environment file

Create `.env` in the root directory:

```env
DB_NAME=your-database-name
DB_PASSWORD=your-database-password
SECRET_KEY=your-django-secret-key
```

### 5. Run the migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create the business owner account

```bash
python manage.py createsuperuser
```

Superusers are treated as business owners. You can also promote a normal user: log in at `/admin/`, open the user and tick **Staff status**.

### 7. Start the development server

```bash
python manage.py runserver
```

Open `http://localhost:8000/`.

## User Roles

| Role           | How to get it                               | What they can do                                                                                     |
| -------------- | ------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Customer       | Sign up at `/signup/`                       | Browse products, add to cart, check out, view their own orders                                       |
| Business owner | `createsuperuser`, or tick **Staff status** | Everything a customer can do, plus create, edit and delete products, and manage all carts and orders |

## Pages

| URL                           | Description                       | Access    |
| ----------------------------- | --------------------------------- | --------- |
| `/`                           | Homepage with featured products   | Public    |
| `/signup/`, `/login/`         | Register and log in               | Public    |
| `/products/`                  | Product list                      | Public    |
| `/products/<id>/`             | Product details and add to cart   | Public    |
| `/products/create/`           | Create product                    | Owner     |
| `/products/<id>/update/`      | Edit product                      | Owner     |
| `/products/<id>/delete/`      | Delete product                    | Owner     |
| `/cart/`                      | Carts (own cart for customers)    | Logged in |
| `/checkout/`                  | Review cart and place order       | Logged in |
| `/order/`                     | Orders (own orders for customers) | Logged in |
| `/order/<id>/update/`         | Edit order, including status      | Owner     |
| `/cart_item/`, `/order_item/` | Raw item management               | Owner     |
| `/admin/`                     | Django admin                      | Owner     |

## Database Models

### User

Django's built-in user model.

| Field         | Type    | Rules                                       |
| ------------- | ------- | ------------------------------------------- |
| `username`    | String  | Required, unique                            |
| `email`       | String  | Optional                                    |
| `password`    | String  | Required, hashed                            |
| `is_staff`    | Boolean | `False` = customer, `True` = business owner |
| `date_joined` | Date    | Generated automatically                     |

### Product

| Field         | Type    | Rules                                |
| ------------- | ------- | ------------------------------------ |
| `name`        | String  | Required, max 80 characters          |
| `description` | Text    | Optional                             |
| `price`       | Decimal | Required, 2 decimal places           |
| `category`    | String  | Optional, max 80 characters          |
| `image`       | Image   | Optional, saved in `media/products/` |
| `stock`       | Integer | Positive, default 0                  |

### Cart

| Field        | Type       | Rules                       |
| ------------ | ---------- | --------------------------- |
| `user`       | One to one | Required, one cart per user |
| `created_at` | Date       | Generated automatically     |

### CartItem

| Field      | Type        | Rules                      |
| ---------- | ----------- | -------------------------- |
| `cart`     | Foreign key | Required, links to Cart    |
| `product`  | Foreign key | Required, links to Product |
| `quantity` | Integer     | Positive, default 1        |

A product can appear only once per cart (`unique_together` on cart and product).

### Order

| Field         | Type        | Rules                                                                       |
| ------------- | ----------- | --------------------------------------------------------------------------- |
| `user`        | Foreign key | Required, links to User                                                     |
| `order_date`  | Date        | Generated automatically                                                     |
| `total_price` | Decimal     | Calculated at checkout                                                      |
| `status`      | String      | `pending`, `paid`, `shipped`, `delivered` or `cancelled`; default `pending` |

### OrderItem

| Field        | Type        | Rules                                 |
| ------------ | ----------- | ------------------------------------- |
| `order`      | Foreign key | Required, links to Order              |
| `product`    | Foreign key | Required, links to Product            |
| `quantity`   | Integer     | Positive, default 1                   |
| `unit_price` | Decimal     | Product price at the time of purchase |

## User Stories

### Customer

- As a visitor, I want to browse devices without logging in, so I can see what the store sells.
- As a visitor, I want to create an account and log in, so I can place orders.
- As a customer, I want to add devices to my cart, so I can buy several items at once.
- As a customer, I want to check out my cart, so my items become an order.
- As a customer, I want to see only my own orders, so my purchases stay private.
- As a customer, I want to be told when an item is out of stock, so I do not order something unavailable.

### Business owner

- As the owner, I want to create, edit and delete products, so the catalog stays up to date.
- As the owner, I want to upload product images, so customers can see what they are buying.
- As the owner, I want to see all customer orders, so I can fulfil them.
- As the owner, I want to update an order's status, so customers know where their order is.
- As the owner, I want stock to drop automatically after each order, so I do not oversell.

## Entity Relationships

![Device Hub ERD](./erd.png)

### Relationships

- A **User** has one **Cart** (one to one).
- A **User** can place many **Orders** (one to many).
- A **Cart** contains many **Cart Items**.
- An **Order** contains many **Order Items**.
- A **Product** can appear in many **Cart Items** and many **Order Items**.

## Future Improvements

- Remove items and update quantities from the cart page
- Search and category filters on the product list
- Success and error messages
- Styling with CSS
