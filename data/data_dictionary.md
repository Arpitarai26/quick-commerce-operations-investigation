# Data Dictionary

## Purpose

This document describes every field contained in the Quick Commerce Operations dataset.

It serves as the primary reference for business definitions, data validation, SQL development, Python analysis, and dashboard creation.

---

# Dataset Overview

| Attribute | Value |
|-----------|-------|
| Dataset Type | Operational Transaction Data |
| Domain | Quick Commerce |
| Granularity | One record represents one customer order |
| Expected Records | Public dataset |
| Primary Key | Order ID |

---

# Column Definitions

## 1. Order ID

| Property | Value |
|----------|-------|
| Data Type | String |
| Description | Unique identifier for each order |
| Business Role | Primary Key |
| Nullable | No |

---

## 2. Platform

| Property | Value |
|----------|-------|
| Data Type | Categorical |
| Description | Quick commerce platform handling the order |
| Example Values | Blinkit, Swiggy Instamart, JioMart |

---

## 3. Order Date & Time

| Property | Value |
|----------|-------|
| Data Type | Datetime |
| Description | Timestamp when the order was placed |

---

## 4. Delivery Time (Minutes)

| Property | Value |
|----------|-------|
| Data Type | Numeric |
| Unit | Minutes |
| Description | Time taken to deliver the order |

Business Rule

Must be greater than zero.

---

## 5. Customer Feedback

| Property | Value |
|----------|-------|
| Data Type | Text |
| Description | Customer comments regarding the order |

---

## 6. Service Rating

| Property | Value |
|----------|-------|
| Data Type | Integer |
| Range | 1–5 |
| Description | Customer satisfaction score |

Business Rule

Rating must be between 1 and 5.

---

## 7. Delivery Distance

| Property | Value |
|----------|-------|
| Data Type | Numeric |
| Unit | Kilometres |
| Description | Distance travelled by delivery partner |

Business Rule

Distance must be positive.

---

## 8. Payment Method

| Property | Value |
|----------|-------|
| Data Type | Categorical |
| Examples | UPI, Card, Wallet, Cash |

---

## 9. Order Value

| Property | Value |
|----------|-------|
| Data Type | Numeric |
| Currency | INR |

Business Rule

Must be positive.

---

## 10. Discount Applied

| Property | Value |
|----------|-------|
| Data Type | Numeric |
| Currency | INR |

Business Rule

Cannot exceed Order Value.

---

## 11. Delivery Charges

| Property | Value |
|----------|-------|
| Data Type | Numeric |
| Currency | INR |

Business Rule

Cannot be negative.

---

## 12. Order Status

| Property | Value |
|----------|-------|
| Data Type | Categorical |

Examples

- Delivered
- Delayed
- Cancelled

---

# Business Granularity

Each row represents one completed operational event (customer order).

No row should represent aggregated information.

---

# Planned Feature Engineering

Additional fields created during the project:

- Order Hour
- Order Day
- Weekday
- Weekend Flag
- Delivery Speed Category
- Discount Percentage
- Net Order Value
- Peak Hour Flag
- High Value Order Flag

These engineered features will support SQL analysis, statistical testing, and Power BI dashboards.