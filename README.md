# Point of Sale (POS) REST CRUD API

This project is a complete backend REST API for a Point of Sale (POS) system built using FastAPI, SQLAlchemy ORM, and PostgreSQL.

## Application Architecture
The project follows a clean, decoupled layer structure to ensure code maintainability:
* Models (app/models/): Contains the SQLAlchemy database models defining tables and columns.
* Schemas (app/schemas/): Contains the Pydantic schemas handling data typing and verification.
* Repositories (app/repositories/): Contains isolated database CRUD transaction queries.
* Services (app/services/): Handles the core business operational logic and error exceptions.
* Routers (app/routers/): Defines all the clean RESTful API endpoint paths.

## Supported Core Domain Entities
The REST API provides complete HTTP endpoints for managing these 9 distinct business layers:
* Products, Categories, and Suppliers
* Customers and System Users
* Sales and Sale Items
* Payments and Unique Sale Receipts

## Database Relationships and Data Integrity
The backend implements strict structural constraints at the database level to ensure data durability:
* Foreign Key Verification: Prevents invalid or floating database rows, such as blocking a sale item if its linked product record does not exist.
* 404 Exception Handling: Detects missing record lookups dynamically and converts them into standard 404 Not Found JSON responses.
* Environment Protection: Centralizes and hides sensitive database connection credentials inside an isolated configuration module.
