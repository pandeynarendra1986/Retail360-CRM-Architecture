
import os
from dotenv import load_dotenv

from sqlalchemy import (
    Boolean,
ForeignKey,
    create_engine,
    Column,
    BigInteger,
    String,
    Date,
    DateTime,
    func
)

from sqlalchemy.orm import sessionmaker, declarative_base


load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL not found. Check your .env file.")


engine = create_engine(DATABASE_URL)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


Base = declarative_base()


# PostgreSQL Customer Table Mapping
class CustomerDB(Base):
    __tablename__ = "customers"

    customer_id = Column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    first_name = Column(String(100), nullable=True)
    last_name = Column(String(100), nullable=True)
    email = Column(String(255), nullable=True)
    mobile_number = Column(String(20), nullable=True)
    date_of_birth = Column(Date, nullable=True)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    updated_at = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now()
    )

# Customer Consent Table Mapping
class CustomerConsentDB(Base):
    __tablename__ = "customer_consent"

    consent_id = Column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )

    customer_id = Column(
        BigInteger,
        ForeignKey("customers.customer_id"),
        nullable=True
    )

    email_consent = Column(Boolean, default=False)
    sms_consent = Column(Boolean, default=False)
    whatsapp_consent = Column(Boolean, default=False)

    consent_date = Column(
        DateTime,
        server_default=func.now()
    )

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
