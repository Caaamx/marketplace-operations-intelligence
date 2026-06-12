# Architecture

## Business Domains

### Revenue

* orders
* order_items
* order_payments
* products

### Operations

* orders
* customers

### Customer Experience

* orders
* order_reviews

### Seller Performance

* order_items
* sellers
* orders

---

# Core Data Model

customers
│
└── orders
│
├── order_items
│       ├── products
│       └── sellers
│
├── order_payments
│
└── order_reviews

---

# Main Relationships

| Source      | Target         | Key         |
| ----------- | -------------- | ----------- |
| customers   | orders         | customer_id |
| orders      | order_items    | order_id    |
| orders      | order_payments | order_id    |
| orders      | order_reviews  | order_id    |
| order_items | products       | product_id  |
| order_items | sellers        | seller_id   |

---

# Data Flow

Raw Data (CSV)
↓
SQL Analysis Layer
↓
Business Metrics
↓
Power BI Dashboard
↓
Business Insights

---

# Tables Used in V1

* customers
* orders
* order_items
* order_payments
* order_reviews
* products
* sellers
* product_category_name_translation

---

# Tables Excluded from V1

* geolocation

Reason:
Out of scope for the MVP. Will be considered in future versions for geographic and logistics analysis.
