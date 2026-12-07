# Retail360 CRM Architecture Lab

**An Enterprise-Style Customer Relationship Management (CRM) Architecture Lab**

A practical CRM architecture project built using Python, FastAPI and PostgreSQL, demonstrating customer data management, consent management, customer segmentation and REST API integration.

## 1. Project Overview

Retail360 CRM is a hands-on enterprise CRM architecture project designed to demonstrate how customer data can be managed through a centralized database and API-driven architecture.

The project focuses on customer data management, communication consent tracking, channel-based segmentation and integration capabilities.

## 2. Architecture Overview

```text
Customer / External Systems
          |
          v
     FastAPI REST APIs
          |
          v
   Pydantic Validation
          |
          v
  SQLAlchemy Data Layer
          |
          v
      PostgreSQL
          |
          v
 Customer Segmentation
          |
          v
 Marketing Automation Readiness
```

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| API Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Data Validation | Pydantic |
| API Documentation | Swagger / OpenAPI |
| Configuration | Python Dotenv |
| Version Control | Git |
| Source Repository | GitHub |

## 4. Project Modules

| Module | Description |
|---|---|
| 01 - Architecture | CRM architecture design |
| 02 - Data Ingestion | Customer data ingestion design |
| 03 - Database | Database schema and SQL scripts |
| 04 - API Integration | REST API integration design |
| 05 - Marketing Automation | Consent and automation design |
| 06 - Documentation | Project documentation |
| 07 - Testing | Testing strategy |
| API | FastAPI application and database connectivity |

## 5. Implemented Capabilities

- Customer creation and retrieval
- Customer profile update and deletion
- Customer search
- Email validation
- Indian mobile number validation
- Date of birth validation
- Duplicate email validation
- Customer communication consent management
- Email, SMS and WhatsApp consent tracking
- Customer channel segmentation
- PostgreSQL database integration
- REST API documentation using Swagger

## 6. Customer Segmentation

The project uses customer consent data to classify customers into channel-based segments.

| Segment | Description |
|---|---|
| ALL CHANNELS | Customer has consented to all three channels |
| MULTI / PARTIAL CHANNEL | Customer has consented to one or more, but not all, channels |
| NO CHANNEL | Customer has not consented to any of the three channels |

The segmentation logic is exposed through the customer segments API and the PostgreSQL view `vw_customer_channel_segments`.

## 7. API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Home |
| GET | `/health` | Health check |
| GET | `/customers` | Retrieve customers |
| POST | `/customers` | Create customer |
| GET | `/customers/search` | Search customer |
| GET | `/customers/segments` | Retrieve customer segments |
| PUT | `/customers/{customer_id}` | Update customer |
| DELETE | `/customers/{customer_id}` | Delete customer |
| PUT | `/customers/{customer_id}/consent` | Update customer consent |

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## 8. Local Setup

### Prerequisites

- Python 3
- PostgreSQL
- Git
- Visual Studio Code

### Clone Repository

```bash
git clone https://github.com/pandeynarendra1986/Retail360-CRM-Architecture.git
cd Retail360-CRM-Architecture
```

### Create Virtual Environment

```bash
py -m venv venv
```

### Activate Virtual Environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv email-validator
```

### Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/retail360_crm
```

Replace `YOUR_PASSWORD` with your own PostgreSQL password.

Do not commit `.env` or expose database credentials.

### Run Application

```bash
python -m uvicorn api.main:app --reload
```

Open Swagger documentation:

`http://127.0.0.1:8000/docs`

## 9. Database Design

The database currently includes:

- `customers`
- `customer_consent`
- `vw_customer_channel_segments`

SQL scripts are maintained in the `03-Database` folder.

## 10. Security and Development Notes

- Database credentials are maintained in environment variables.
- `.env` and the Python virtual environment are excluded through `.gitignore`.
- Input validation is implemented for customer data.
- Authentication, authorization, production deployment and automated CI/CD are future enhancements.

## 11. Future Enhancements

- Customer 360 unified profile
- Event-driven architecture
- Data ingestion pipelines
- API authentication and authorization
- Marketing automation journeys
- Campaign orchestration
- Customer engagement tracking
- Cloud deployment
- Monitoring and observability
- Automated testing and CI/CD

## 12. Project Objective

The objective is to develop a practical enterprise-style CRM architecture lab that demonstrates customer data architecture, API development, database integration, consent management and marketing automation readiness.

---

**Project:** Retail360 CRM Architecture Lab  
**Technology:** Python | FastAPI | PostgreSQL | SQLAlchemy  
**Repository:** https://github.com/pandeynarendra1986/Retail360-CRM-Architecture

**Status:** Active Development