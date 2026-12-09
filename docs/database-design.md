
# Inventory Management API - Database Design

## 1. Database Overview

- Database Engine: PostgreSQL 17
- Database Name: inventory_db
- ORM: SQLAlchemy
- Migration Tool: Alembic

The database supports product classification, supplier management, product inventory, and inventory transaction history.

## 2. Tables

### Categories

Stores product classifications.

| Column | Description |
|---|---|
| category_id | Primary Key |
| category_name | Unique, Required |
| description | Optional description |

### Suppliers

Stores supplier information.

| Column | Description |
|---|---|
| supplier_id | Primary Key |
| supplier_name | Required |
| email | Supplier email |
| phone | Supplier phone number |

### Products

Stores inventory product information.

| Column | Description |
|---|---|
| product_id | Primary Key |
| category_id | Foreign Key |
| supplier_id | Nullable Foreign Key |
| sku | Unique, Required |
| product_name | Required |
| description | Optional description |
| unit_price | Numeric |
| quantity_in_stock | Integer |
| reorder_level | Integer |

### Inventory Transactions

Records inventory movements and adjustments.

| Column | Description |
|---|---|
| transaction_id | Primary Key |
| product_id | Foreign Key |
| transaction_type | Type of inventory movement |
| quantity | Transaction quantity |
| created_at | Transaction timestamp |
| notes | Optional transaction notes |

Supported transaction types:

- STOCK_IN
- STOCK_OUT
- ADJUSTMENT_IN
- ADJUSTMENT_OUT

## 3. Table Relationships

- Categories → Products: One-to-Many
- Suppliers → Products: One-to-Many
- Products → Inventory Transactions: One-to-Many

A product belongs to a category and may optionally reference a supplier.

Each inventory transaction references one product. Transaction history is retained to provide an audit trail of stock movements.

## 4. Data Integrity

The database and application enforce important integrity rules:

- Category names and product SKUs must be unique.
- Product prices and stock quantities cannot be negative.
- Inventory transaction quantities must be positive.
- Products with transaction history cannot be deleted.
- Inventory withdrawals cannot exceed available stock.
- Foreign key relationships protect related records.
