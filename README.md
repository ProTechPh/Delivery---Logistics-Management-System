# Delivery & Logistics Management System

A FastAPI backend application for managing deliveries, routes, couriers, and tracking using MongoDB.

## Features

- **Courier Management**: Create, read, update, and delete courier information
- **Route Management**: Manage delivery routes with waypoints
- **Delivery Management**: Track deliveries with status updates
- **Location Tracking**: Record and retrieve location history for deliveries

## Tech Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **MongoDB**: NoSQL database for flexible data storage
- **Motor**: Async MongoDB driver for Python
- **Pydantic v2**: Data validation using Python type annotations

## Prerequisites

- Python 3.10 or higher
- MongoDB 4.4 or higher (running locally or remotely)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd "Delivery & Logistics Management System"
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the root directory:
```env
MONGODB_URL=mongodb://localhost:27017
MONGODB_DATABASE=delivery_logistics
API_TITLE=Delivery & Logistics Management System
API_VERSION=1.0.0
API_PREFIX=/api/v1
CORS_ORIGINS=["*"]
```

## Running the Application

1. Make sure MongoDB is running on your system.

2. Start the FastAPI server:
```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive API Docs (Swagger)**: http://localhost:8000/docs
- **Alternative API Docs (ReDoc)**: http://localhost:8000/redoc

## Docker

Use the published Docker image:
```bash
docker pull jericko134/delivery-logistic-management-system
```

## API Endpoints

### Couriers

- `POST /api/v1/couriers` - Create a new courier
- `GET /api/v1/couriers` - Get all couriers (with pagination)
- `GET /api/v1/couriers/{courier_id}` - Get a specific courier
- `PUT /api/v1/couriers/{courier_id}` - Update a courier
- `DELETE /api/v1/couriers/{courier_id}` - Delete a courier

### Routes

- `POST /api/v1/routes` - Create a new route
- `GET /api/v1/routes` - Get all routes (with pagination)
- `GET /api/v1/routes/{route_id}` - Get a specific route
- `PUT /api/v1/routes/{route_id}` - Update a route
- `DELETE /api/v1/routes/{route_id}` - Delete a route

### Deliveries

- `POST /api/v1/deliveries` - Create a new delivery
- `GET /api/v1/deliveries` - Get all deliveries (with pagination and filters)
- `GET /api/v1/deliveries/{delivery_id}` - Get a specific delivery
- `PUT /api/v1/deliveries/{delivery_id}` - Update a delivery
- `PATCH /api/v1/deliveries/{delivery_id}/status` - Update delivery status
- `DELETE /api/v1/deliveries/{delivery_id}` - Delete a delivery

### Tracking

- `POST /api/v1/tracking` - Record a new tracking location
- `GET /api/v1/tracking/{delivery_id}` - Get all tracking records for a delivery
- `GET /api/v1/tracking/{delivery_id}/latest` - Get the latest tracking record for a delivery

## Data Models

### Courier

- `id`: Unique identifier (MongoDB ObjectId as string)
- `name`: Courier name
- `phone`: Contact phone number
- `email`: Contact email (optional)
- `status`: Courier status (available, busy, offline)
- `vehicle_type`: Vehicle type (optional)
- `vehicle_number`: Vehicle registration number (optional)
- `current_location`: Current location coordinates (optional)
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

### Route

- `id`: Unique identifier (MongoDB ObjectId as string)
- `name`: Route name
- `waypoints`: List of waypoints (minimum 2)
- `estimated_duration_minutes`: Estimated duration in minutes (optional)
- `estimated_distance_km`: Estimated distance in kilometers (optional)
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

### Delivery

- `id`: Unique identifier (MongoDB ObjectId as string)
- `pickup_address`: Pickup location
- `delivery_address`: Delivery location
- `recipient_name`: Recipient name
- `recipient_phone`: Recipient phone number
- `description`: Delivery description (optional)
- `priority`: Delivery priority (normal, high, urgent)
- `status`: Delivery status (pending, in_transit, delivered, cancelled)
- `courier_id`: Assigned courier ID (optional)
- `route_id`: Assigned route ID (optional)
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp
- `delivered_at`: Delivery completion timestamp (optional)

### Tracking

- `id`: Unique identifier (MongoDB ObjectId as string)
- `delivery_id`: Delivery ID
- `courier_id`: Courier ID
- `latitude`: Latitude coordinate
- `longitude`: Longitude coordinate
- `timestamp`: Tracking timestamp

## Error Handling

The API returns appropriate HTTP status codes:

- `200 OK`: Successful GET, PUT, PATCH requests
- `201 Created`: Successful POST requests
- `204 No Content`: Successful DELETE requests
- `400 Bad Request`: Invalid request data
- `404 Not Found`: Resource not found
- `409 Conflict`: Resource conflict
- `422 Unprocessable Entity`: Validation errors

## Project Structure

```
delivery_logistics/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app entry point
│   ├── config.py               # Configuration settings
│   ├── database.py             # MongoDB connection setup
│   ├── models/                 # Pydantic models (schemas)
│   │   ├── __init__.py
│   │   ├── courier.py
│   │   ├── delivery.py
│   │   ├── route.py
│   │   └── tracking.py
│   ├── routers/                # API route handlers
│   │   ├── __init__.py
│   │   ├── couriers.py
│   │   ├── deliveries.py
│   │   ├── routes.py
│   │   └── tracking.py
│   ├── services/               # Business logic
│   │   ├── __init__.py
│   │   ├── courier_service.py
│   │   ├── delivery_service.py
│   │   ├── route_service.py
│   │   └── tracking_service.py
│   └── utils/                  # Utility functions
│       ├── __init__.py
│       └── exceptions.py
├── requirements.txt
└── README.md
```

## Development

### Running in Development Mode

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Environment Variables

All configuration is managed through environment variables. See `app/config.py` for available settings.

## License

This project is open source and available under the MIT License.

