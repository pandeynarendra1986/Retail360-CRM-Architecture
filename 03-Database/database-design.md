
# Retail360 - Customer Database Design

## 1. Database Overview

Database: PostgreSQL

Purpose: Store and manage unified customer information for CRM operations.

## 2. Customer Master Table

Table Name: customers

| Column | Data Type | Description |
|---|---|---|
| customer_id | BIGINT | Primary Key |
| first_name | VARCHAR(100) | Customer First Name |
| last_name | VARCHAR(100) | Customer Last Name |
| email | VARCHAR(255) | Customer Email |
| mobile | VARCHAR(20) | Mobile Number |
| date_of_birth | DATE | Customer DOB |
| gender | VARCHAR(20) | Gender |
| city | VARCHAR(100) | Customer City |
| country | VARCHAR(100) | Country |
| created_at | TIMESTAMP | Record Created Date |
| updated_at | TIMESTAMP | Last Updated Date |

## 3. Consent Table

Table Name: customer_consent

| Column | Data Type |
|---|---|
| consent_id | BIGINT |
| customer_id | BIGINT |
| email_consent | BOOLEAN |
| sms_consent | BOOLEAN |
| whatsapp_consent | BOOLEAN |
| consent_date | TIMESTAMP |

## 4. Database Relationships

- One customer can have multiple consent records.
- customer_id connects customers and customer_consent.
- Customer ID is the primary key in customers.
- customer_id is a foreign key in customer_consent.

## 5. Future Enhancements

- Customer transaction history
- Customer segmentation
- Campaign engagement history
- Loyalty points
- Data retention policies
