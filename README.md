# Inventory Management API

A RESTful inventory management system built with **Python, FastAPI, SQLAlchemy, and PostgreSQL**. This project provides an API for managing products, categories, suppliers, and inventory transactions while maintaining accurate stock levels.

The system supports inventory additions, withdrawals, and adjustments, with validation to prevent invalid transactions and insufficient-stock withdrawals.

## Features

- **Category Management:** Create, retrieve, update, and delete product categories.
- **Supplier Management:** Manage supplier records and contact information.
- **Product Management:** Manage products, SKUs, prices, categories, suppliers, and stock levels.
- **Inventory Transactions:** Record stock additions, withdrawals, and adjustments.
- **Stock Validation:** Prevent withdrawals that exceed available inventory.
- **Transaction History:** Retrieve inventory transaction records.
- **Data Integrity:** Enforce database relationships, constraints, and validation.
- **Automated Testing:** Test API functionality and error handling with pytest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| FastAPI | REST API framework |
| PostgreSQL 17 | Relational database |
| SQLAlchemy | ORM and database operations |
| Pydantic | Data validation and settings |
| Alembic | Database migrations |
| Docker Compose | PostgreSQL container management |
| Pytest | Automated testing |
| HTTPX | API testing |

## Project Structure

```text
inventory-api/
├── alembic/                 # Database migrations
├── app/
│   ├── api/routes/          # API endpoints
│   ├── core/                # Application configuration
│   ├── db/                  # Database connection
│   ├── models/              # SQLAlchemy models
│   ├── schemas/             # Pydantic schemas
│   └── services/            # Business logic
├── docs/
│   └── database-design.md   # Database documentation
├── tests/                   # Automated tests
├── .env.example             # Environment template
├── alembic.ini
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Database Design

The application uses PostgreSQL with four primary entities and an inventory transaction history table.

- **Categories:** Organizes products into classifications.
- **Suppliers:** Stores supplier contact information.
- **Products:** Stores product details, SKUs, pricing, and current stock quantities.
- **Inventory Transactions:** Records stock movements and adjustments.

Products reference categories and optionally reference suppliers. Inventory transactions reference products to maintain a history of stock changes.

See [Database Design](docs/database-design.md) for additional details.

## Getting Started

### Prerequisites

Install the following:

- Python 3.12 or later
- Docker Desktop or Docker Engine with Docker Compose
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Ohughes-9312/inventory-api.git
cd inventory-api
```

### 2. Create and Activate a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create your local environment file:

```bash
cp .env.example .env
```

Update `.env` with your local database settings.

The PostgreSQL username, password, and database name must match the settings used by Docker Compose. Keep your actual `.env` file private and never commit it.

### 5. Start PostgreSQL

```bash
docker compose up -d
```

Check the database container:

```bash
docker compose ps
```

Wait until its status reports healthy.

### 6. Apply Database Migrations

```bash
alembic upgrade head
```

### 7. Start the API

```bash
uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

### 8. Explore the API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Inventory Transaction Types

The API supports four transaction types:

| Transaction Type | Description |
|---|---|
| `STOCK_IN` | Adds inventory to available stock |
| `STOCK_OUT` | Removes inventory from available stock |
| `ADJUSTMENT_IN` | Increases stock through an inventory adjustment |
| `ADJUSTMENT_OUT` | Decreases stock through an inventory adjustment |

Successful transactions update the product's stock quantity and create a transaction history record.

Withdrawals exceeding available inventory are rejected. Failed transactions do not create inventory history records.

## Running Automated Tests

Run the complete test suite:

```bash
python3 -m pytest -v
```

The current test suite contains **37 passing tests** covering:

- API health checks
- Category operations
- Supplier operations
- Product operations
- Inventory transaction processing
- Stock validation
- Error handling
- Database relationship constraints

## Development Goals

This project demonstrates practical experience with:

- Relational database design
- REST API development
- SQLAlchemy ORM relationships
- Database migrations
- Environment-based configuration
- Containerized database services
- Automated API testing
- Inventory and transaction management

## Future Improvements

Potential enhancements include:

- Authentication and role-based access control
- Inventory reporting and analytics
- Low-stock notifications
- Pagination and filtering
- Production deployment and CI/CD integration

## Author

**Okoye Hughes**

GitHub: [Ohughes-9312](https://github.com/Ohughes-9312)
