
from fastapi import FastAPI, Depends, HTTPException
import re
from pydantic import BaseModel, EmailStr, field_validator
from sqlalchemy.orm import Session
from sqlalchemy import func, text
from typing import Optional
from datetime import date

from api.database import engine, SessionLocal, CustomerDB, CustomerConsentDB

app = FastAPI(
    title="Retail360 CRM API",
    description="Enterprise CRM Architecture Lab",
    version="1.0.0"
)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {
        "message": "Welcome to Retail360 CRM Architecture",
        "status": "API is running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "application": "Retail360 CRM"
    }

# Customer Data Model
class Customer(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    mobile_number: Optional[str] = None
    date_of_birth: Optional[date] = None

    @field_validator("mobile_number")
    @classmethod
    def validate_mobile_number(cls, value):
        if value is None:
            return value

        number = re.sub(r"[\s-]", "", value)

        if not re.fullmatch(r"(?:\+91)?[6-9]\d{9}", number):
            raise ValueError(
                "Enter a valid 10-digit Indian mobile number"
            )

        return number[-10:]

    @field_validator("date_of_birth")
    @classmethod
    def validate_date_of_birth(cls, value):
        if value and value > date.today():
            raise ValueError(
                "Date of birth cannot be in the future"
            )
        return value

# Customer Consent Request Model
class ConsentUpdate(BaseModel):
    email_consent: bool
    sms_consent: bool
    whatsapp_consent: bool

# GET API - Retrieve All Customers
@app.get("/customers")
def get_customers(db: Session = Depends(get_db)):

    customers = db.query(CustomerDB).all()

    return {
        "total_customers": len(customers),
        "customers": [
            {
                "customer_id": c.customer_id,
                "first_name": c.first_name,
                "last_name": c.last_name,
                "email": c.email,
                "mobile_number": c.mobile_number,
                "date_of_birth": c.date_of_birth
            }
            for c in customers
        ]
    }

# GET API - Customer Segmentation
@app.get("/customers/segments")
def get_customer_segments(db: Session = Depends(get_db)):

    result = db.execute(
        text("""
            SELECT *
            FROM vw_customer_channel_segments
            ORDER BY customer_id
        """)
    )

    rows = result.mappings().all()

    return {
        "total_customers": len(rows),
        "segments": [dict(row) for row in rows]
    }

# GET API - Search Customer by ID or Email
@app.get("/customers/search")
def search_customer(
    customer_id: Optional[int] = None,
    email: Optional[str] = None,
    db: Session = Depends(get_db)
):

    if customer_id is None and not email:
        raise HTTPException(
            status_code=400,
            detail="Please provide customer_id or email"
        )

    query = db.query(CustomerDB)

    if customer_id is not None:
        query = query.filter(
            CustomerDB.customer_id == customer_id
        )

    if email:
        query = query.filter(
            func.lower(CustomerDB.email) == email.strip().lower()
        )

    customer = query.first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return {
        "customer_id": customer.customer_id,
        "first_name": customer.first_name,
        "last_name": customer.last_name,
        "email": customer.email,
        "mobile_number": customer.mobile_number,
        "date_of_birth": customer.date_of_birth
    }

# POST API - Create New Customer

@app.post("/customers")
def create_customer(
    customer: Customer,
    db: Session = Depends(get_db)
):
    existing_customer = db.query(CustomerDB).filter(
        func.lower(CustomerDB.email) == str(customer.email).lower()
    ).first()

    if existing_customer:
        raise HTTPException(
            status_code=409,
            detail="Customer with this email already exists"
        )
    new_customer = CustomerDB(
        first_name=customer.first_name,
        last_name=customer.last_name,
        email=customer.email,
        mobile_number=customer.mobile_number,
        date_of_birth=customer.date_of_birth
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return {
        "message": "Customer created successfully",
        "customer_id": new_customer.customer_id,
        "first_name": new_customer.first_name,
        "last_name": new_customer.last_name,
        "email": new_customer.email
    }
# PUT API - Update Customer
@app.put("/customers/{customer_id}")
def update_customer(
    customer_id: int,
    customer: Customer,
    db: Session = Depends(get_db)
):

    existing_customer = db.query(CustomerDB).filter(
        CustomerDB.customer_id == customer_id
    ).first()

    if not existing_customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    duplicate_email = db.query(CustomerDB).filter(
        func.lower(CustomerDB.email) == str(customer.email).lower(),
        CustomerDB.customer_id != customer_id
    ).first()

    if duplicate_email:
        raise HTTPException(
            status_code=409,
            detail="Email already belongs to another customer"
        )

    existing_customer.first_name = customer.first_name
    existing_customer.last_name = customer.last_name
    existing_customer.email = str(customer.email)
    existing_customer.mobile_number = customer.mobile_number
    existing_customer.date_of_birth = customer.date_of_birth

    db.commit()
    db.refresh(existing_customer)

    return {
        "message": "Customer updated successfully",
        "customer_id": existing_customer.customer_id,
        "first_name": existing_customer.first_name,
        "last_name": existing_customer.last_name,
        "email": existing_customer.email
    }
    # DELETE API - Delete Customer
@app.delete("/customers/{customer_id}")
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):

    customer = db.query(CustomerDB).filter(
        CustomerDB.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    db.delete(customer)
    db.commit()

    return {
        "message": "Customer deleted successfully",
        "customer_id": customer_id
    }


# PUT API - Update Customer Consent
@app.put("/customers/{customer_id}/consent")
def update_customer_consent(
    customer_id: int,
    consent: ConsentUpdate,
    db: Session = Depends(get_db)
):

    customer = db.query(CustomerDB).filter(
        CustomerDB.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    consent_record = db.query(CustomerConsentDB).filter(
        CustomerConsentDB.customer_id == customer_id
    ).first()

    if consent_record:
        consent_record.email_consent = consent.email_consent
        consent_record.sms_consent = consent.sms_consent
        consent_record.whatsapp_consent = consent.whatsapp_consent
        consent_record.consent_date = func.now()

        message = "Customer consent updated successfully"

    else:
        consent_record = CustomerConsentDB(
            customer_id=customer_id,
            email_consent=consent.email_consent,
            sms_consent=consent.sms_consent,
            whatsapp_consent=consent.whatsapp_consent
        )

        db.add(consent_record)
        message = "Customer consent created successfully"

    try:
        db.commit()
        db.refresh(consent_record)
    except Exception:
        db.rollback()
        raise

    return {
        "message": message,
        "customer_id": customer_id,
        "email_consent": consent_record.email_consent,
        "sms_consent": consent_record.sms_consent,
        "whatsapp_consent": consent_record.whatsapp_consent
    }

# GET API - Customer 360 Profile
@app.get("/customers/{customer_id}/360")
def get_customer_360(
    customer_id: int,
    db: Session = Depends(get_db)
):
    # Get customer profile
    customer = db.query(CustomerDB).filter(
        CustomerDB.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    # Get customer consent
    consent_record = db.query(CustomerConsentDB).filter(
        CustomerConsentDB.customer_id == customer_id
    ).first()

    email_consent = consent_record.email_consent if consent_record else False
    sms_consent = consent_record.sms_consent if consent_record else False
    whatsapp_consent = consent_record.whatsapp_consent if consent_record else False

    # Calculate customer segment
    if email_consent and sms_consent and whatsapp_consent:
        customer_segment = "ALL CHANNELS"
    elif email_consent or sms_consent or whatsapp_consent:
        customer_segment = "MULTI / PARTIAL CHANNEL"
    else:
        customer_segment = "NO CHANNEL"

    # Return Customer 360 Profile
    return {
        "customer_id": customer.customer_id,
        "profile": {
            "first_name": customer.first_name,
            "last_name": customer.last_name,
            "email": customer.email,
            "mobile_number": customer.mobile_number,
            "date_of_birth": customer.date_of_birth
        },
        "consent": {
            "email_consent": email_consent,
            "sms_consent": sms_consent,
            "whatsapp_consent": whatsapp_consent
        },
        "customer_segment": customer_segment
    }