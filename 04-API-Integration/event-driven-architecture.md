# Retail360 CRM – Event-Driven Architecture

## 1. Overview

The Retail360 CRM Event-Driven Architecture introduces an event-based integration model to enable scalable, loosely coupled communication between CRM services and downstream enterprise systems.

The architecture is designed to process customer lifecycle events and make relevant customer information available to connected systems such as Marketing Automation Platforms, Analytics Platforms and Customer Engagement Services.

**Important:** This document describes the proposed target architecture. The current Retail360 implementation uses synchronous FastAPI and PostgreSQL integration. Event publishing and message broker integration are future implementation phases.

## 2. Business Objectives

The primary objectives are:

- Enable real-time customer event processing.
- Decouple CRM services from downstream applications.
- Support scalable integration with marketing automation platforms.
- Distribute customer profile and consent changes.
- Enable reliable event delivery and processing.
- Support future integration with cloud-based data platforms.

## 3. High-Level Architecture

```text
             Customer / External Systems
                        |
                        v
                  FastAPI Layer
                        |
                        v
               CRM Business Services
                        |
             +----------+----------+
             |                     |
             v                     v
       PostgreSQL             Event Publisher
       Customer DB                  |
       Consent DB                   v
       Customer 360             Event Broker
                                  (Kafka /
                                  RabbitMQ)
                                      |
                   +------------------+------------------+
                   |                  |                  |
                   v                  v                  v
             Marketing           Analytics           Customer
             Automation          Platform           Engagement
             Platform                                Services
```

## 4. Core Architecture Components

### 4.1 API Layer

The FastAPI layer exposes REST endpoints for customer operations.

Responsibilities:

- Receive customer requests.
- Validate incoming data.
- Invoke CRM business services.
- Return API responses.
- Initiate event publishing after successful business transactions.

### 4.2 CRM Business Services

The business services manage customer-related operations.

Responsibilities:

- Customer profile management.
- Customer consent management.
- Customer segmentation.
- Customer 360 profile aggregation.
- Business rule validation.

### 4.3 PostgreSQL Database

PostgreSQL acts as the primary transactional database.

Current database objects:

- `customers`
- `customer_consent`
- `vw_customer_channel_segments`

### 4.4 Event Publisher

The event publisher creates event messages after relevant CRM business operations.

Example events:

- `customer.created`
- `customer.updated`
- `customer.consent.updated`
- `customer.deleted`

Each event should contain a unique event ID, event type, timestamp, entity identifier and event payload.

### 4.5 Event Broker

The event broker provides asynchronous communication between CRM and downstream applications.

Potential technologies:

- Apache Kafka
- RabbitMQ
- AWS Simple Notification Service (SNS)
- AWS Simple Queue Service (SQS)
- Azure Service Bus

Technology selection will depend on throughput, ordering, durability, cloud strategy and operational requirements.

### 4.6 Event Consumers

Event consumers subscribe to relevant event types and perform downstream activities.

Examples:

- Marketing Automation Consumer
- Customer Analytics Consumer
- Data Lake Consumer
- Notification Consumer

## 5. Customer Lifecycle Events

| Event | Trigger | Potential Consumer |
|---|---|---|
| customer.created | New customer created | CRM Marketing |
| customer.updated | Customer profile updated | Customer 360 |
| customer.consent.updated | Communication consent changed | Marketing Automation |
| customer.deleted | Customer deletion requested | Downstream data services |

## 6. Event Message Structure

All events should follow a consistent event envelope.

Example:

```json
{
  "event_id": "evt-10001",
  "event_type": "customer.consent.updated",
  "event_version": "1.0",
  "event_timestamp": "2026-12-07T10:30:00Z",
  "source": "retail360-crm",
  "customer_id": 6,
  "data": {
    "email_consent": true,
    "sms_consent": true,
    "whatsapp_consent": false
  }
}
```

The example represents a proposed event contract, not an event currently published by the application.

## 7. Event Processing Flow

### Scenario: Customer Consent Updated

1. Customer updates communication preferences.
2. FastAPI receives the consent update request.
3. Pydantic validates the request.
4. CRM business service updates the PostgreSQL consent record.
5. A corresponding event is recorded for publishing.
6. Event publisher sends the event to the message broker.
7. Marketing Automation Consumer receives the event.
8. The consumer evaluates the updated channel permissions.
9. Downstream marketing systems update their communication eligibility.

**Consent enforcement requirement:** When a customer withdraws consent, downstream systems must stop using the withdrawn channel as soon as the change is processed. Failed event delivery must not be treated as permission to continue messaging.

## 8. Reliability and Fault Tolerance

Enterprise event processing must account for temporary service failures, duplicate messages and delayed processing.

### Transactional Outbox Pattern

The recommended design is to introduce an `event_outbox` table.

The customer transaction and its corresponding event record should be committed in the same database transaction.

A background publisher then reads unpublished outbox records and publishes them to the broker.

This reduces the risk of saving a customer change without recording the corresponding event.

### Idempotent Processing

Consumers should identify messages using `event_id`.

Repeated delivery of the same event must not produce duplicate business actions.

### Retry Mechanism

Temporary failures should trigger controlled retries with backoff.

### Dead Letter Queue

Messages that repeatedly fail processing should be moved to a Dead Letter Queue for investigation and controlled replay.

### Event Ordering

Where event order matters, events should be partitioned or processed using a customer-specific ordering key.

## 9. Security and Privacy

The event architecture must follow enterprise security principles.

- Use encrypted communication between services.
- Apply authentication and authorization to event producers and consumers.
- Do not include unnecessary personally identifiable information in event payloads.
- Use customer identifiers where possible.
- Protect consent and preference data.
- Maintain event audit history.
- Define data retention and deletion policies.
- Never publish database credentials or API secrets in source control.

## 10. Monitoring and Observability

The platform should monitor:

| Metric | Purpose |
|---|---|
| Events Published | Total events published |
| Events Processed | Successfully processed events |
| Failed Events | Events that failed processing |
| Retry Count | Number of processing retries |
| Queue Lag | Delay between publishing and consumption |
| Processing Latency | Time taken to process events |
| Dead Letter Count | Events requiring investigation |

Centralized logging and correlation IDs should help trace an event across multiple systems.

## 11. Technology Considerations

| Capability | Proposed Technology |
|---|---|
| REST API | FastAPI |
| Transactional Database | PostgreSQL |
| ORM | SQLAlchemy |
| Event Broker | Apache Kafka / RabbitMQ |
| Background Processing | Python Workers |
| Cloud Messaging | AWS SNS/SQS or Azure Service Bus |
| Monitoring | Prometheus / Grafana |
| API Documentation | OpenAPI / Swagger |
| Version Control | Git / GitHub |

These are technology options for future development, not components currently deployed in the lab.

## 12. Implementation Roadmap

| Phase | Activity | Status |
|---|---|---|
| 1 | Customer API implementation | Completed |
| 2 | Customer consent management | Completed |
| 3 | Customer segmentation | Completed |
| 4 | Customer 360 API | Completed |
| 5 | Event architecture documentation | In progress |
| 6 | Event outbox database design | Planned |
| 7 | Event publisher development | Planned |
| 8 | Message broker integration | Planned |
| 9 | Marketing Automation consumer | Planned |
| 10 | Monitoring and reliability testing | Planned |

## 13. Future Enterprise Integrations

The architecture can be extended to integrate with:

- Adobe Campaign Classic
- Braze
- Salesforce Marketing Cloud
- Customer Data Platforms
- Enterprise Data Lakes
- Cloud Analytics Platforms

These integrations will require secure API contracts, event mapping, identity resolution and consent synchronization.

## 14. Conclusion

The proposed Retail360 CRM Event-Driven Architecture provides a foundation for scalable, asynchronous and loosely coupled enterprise integrations.

It extends the existing CRM API and database capabilities towards a distributed architecture that can support customer engagement, marketing automation and analytics use cases.