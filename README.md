# Online E-Commerce System (Django + MySQL)

A full-featured e-commerce web app: browse products by category, search, add to
cart, checkout, and view order history. Built with Django, HTML/CSS (no JS
framework needed), and MySQL.

## Features
- Product catalog with categories, search, and stock tracking
- User signup/login/logout (Django auth)
- Session-independent cart (stored per-user in DB)
- Checkout flow that creates an Order + OrderItems and decrements stock
- Order history page
- Django admin panel for managing products/categories/orders

## Tech Stack
Python (Django 6), HTML, CSS, MySQL

---

## Setup Steps

### 1. Install prerequisites
- Python 3.10+
- MySQL Server (running locally, or update HOST in settings.py for a remote DB)

### 2. Create and activate a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```
> **Windows note:** if `mysqlclient` fails to install, download the matching
> wheel from https://www.lfd.uci.edu/~gohlke/pythonlibs/#mysqlclient, or use
> `pip install pymysql` instead and add these two lines to the top of
> `ecommerce_project/__init__.py`:
> ```python
> import pymysql
> pymysql.install_as_MySQLdb()
> ```

### 4. Create the MySQL database
```sql
CREATE DATABASE ecommerce_db;
```

### 5. Configure database credentials
Open `ecommerce_project/settings.py` and update the `DATABASES` block with
your MySQL username/password:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'ecommerce_db',
        'USER': 'root',
        'PASSWORD': 'your_mysql_password',   # <-- change this
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 6. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create an admin superuser (to access /admin/)
```bash
python manage.py createsuperuser
```

### 8. (Optional) Load sample products
```bash
python manage.py load_sample_data
```
This adds 3 categories (Electronics, Books, Fashion) with 10 sample products.

### 9. Run the development server
```bash
python manage.py runserver
```
Visit **http://127.0.0.1:8000/** in your browser.

---

## App URLs
| URL | Description |
|---|---|
| `/` | Product listing (search + category filter) |
| `/product/<slug>/` | Product detail page |
| `/signup/`, `/login/`, `/logout/` | Auth |
| `/cart/` | View/update/remove cart items |
| `/cart/add/<product_id>/` | Add product to cart |
| `/checkout/` | Shipping form + place order |
| `/orders/` | Order history |
| `/admin/` | Django admin (manage products, orders) |

## Project Structure
```
ecommerce_project/
├── ecommerce_project/      # Project settings, root urls
├── store/                  # Main app: models, views, forms, admin
│   ├── management/commands/load_sample_data.py
│   └── migrations/
├── templates/store/        # All HTML templates (extend base.html)
├── static/css/style.css    # Single stylesheet
├── requirements.txt
└── manage.py
```

## Adding Product Images
Go to `/admin/`, open a Product, and upload an image via the `image` field.
Uploaded images are served from `/media/products/` in development
(`MEDIA_ROOT` is already configured).

## Notes / Things You Can Extend
- Add payment gateway integration (Razorpay/Stripe) at the checkout step
- Add product reviews/ratings model
- Add pagination to the product list for large catalogs
- Switch `DEBUG = False` and set `ALLOWED_HOSTS` before deploying
