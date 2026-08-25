# Little Lemon Restaurant API

A RESTful API for the Little Lemon restaurant, providing menu, cart, order, and user management. Built with Django REST Framework, Djoser authentication, and Swagger documentation.

## Features

- User registration and token authentication
- Menu items with categories
- Filtering, searching, ordering, and pagination
- Cart management (add, view, clear)
- Order placement from cart
- Manager and delivery crew group management
- Role-based permissions (Customer, Manager, Delivery crew)
- Throttling to prevent abuse
- Interactive API documentation (Swagger/OpenAPI)
- Seed data command for quick demo

## Tech Stack

- Python 3.10
- Django 5.2
- Django REST Framework
- Djoser
- Django Filter
- drf-spectacular
- SQLite (default)

## Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/little-lemon-api.git
   cd little-lemon-api
Create and activate a virtual environment:

bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Install dependencies:

bash
pip install -r requirements.txt
Run migrations:

bash
python manage.py migrate
(Optional) Seed sample data:

bash
python manage.py seed_data
Create a superuser to access admin:

bash
python manage.py createsuperuser
Run the development server:

bash
python manage.py runserver
Access the API at http://127.0.0.1:8000/api/.
Swagger docs at http://127.0.0.1:8000/api/docs/.
Admin panel at http://127.0.0.1:8000/admin/.

API Endpoints
Authentication
POST /auth/users/ – Register

POST /auth/token/login/ – Obtain auth token

POST /auth/token/logout/ – Logout

Menu
GET /api/menu-items/ – List menu items (auth required)

POST /api/menu-items/ – Create item (Manager only)

GET /api/menu-items/{id}/ – Retrieve item

PUT/PATCH/DELETE /api/menu-items/{id}/ – Modify (Manager only)

GET /api/categories/ – List categories

User Group Management (Manager only)
GET/POST /api/groups/manager/users/

DELETE /api/groups/manager/users/{id}/

GET/POST /api/groups/delivery-crew/users/

DELETE /api/groups/delivery-crew/users/{id}/

Cart
GET/POST /api/cart/menu-items/

DELETE /api/cart/menu-items/

Orders
GET/POST /api/orders/

GET /api/orders/{id}/

PUT/PATCH/DELETE /api/orders/{id}/

Permissions
Customer: Browse menu, manage own cart, place orders, view own orders.

Delivery crew: View assigned orders, update order status.

Manager: Full CRUD on menu items, assign/remove managers and delivery crew, view all orders.

Project Structure
text
LittleLemon/
├── LittleLemon/          # Project settings
├── LittleLemonAPI/       # Main API app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── permissions.py
│   ├── admin.py
│   └── management/
│       └── commands/
│           └── seed_data.py
├── manage.py
└── requirements.txt

License
MIT

text

---

### Next steps:
1. Replace `your-username` with your actual GitHub username.
2. Save this as `README.md` in your project root.
3. Push your code to GitHub using the command line steps I provided earlier.

If you need any more adjustments (e.g., add deployment instructions, live demo link), just let me know!
