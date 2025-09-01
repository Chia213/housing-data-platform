# Housing Data Platform

A comprehensive housing data management platform built with FastAPI and PostgreSQL. This platform provides a complete solution for managing housing listings, users, realtors, and property-related data.

## Features

### Core Functionality
- **User Management**: Complete CRUD operations for user accounts with different user types
- **Housing Listings**: Full property listing management with detailed property information
- **Realtor Management**: Specialized user accounts for real estate professionals
- **Search & Filter**: Advanced search functionality for properties based on price, rooms, and other criteria
- **Favorites System**: Users can save and manage their favorite property listings
- **Data Validation**: Robust input validation using Pydantic schemas

### Technical Features
- RESTful API design with comprehensive endpoints
- PostgreSQL database with properly structured relationships
- Custom exception handling for better error management
- Database connection management and table creation automation
- Enum-based status management for listings

## Technology Stack

- **Backend Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM/Database Access**: psycopg2 with RealDictCursor
- **Data Validation**: Pydantic
- **Environment Management**: python-dotenv
- **Development Server**: Uvicorn

## Project Structure

```
housing-data-platform/
├── app.py              # Main FastAPI application with all endpoints
├── db_setup.py         # Database connection and table creation
├── db.py              # Database query functions
├── schemas.py         # Pydantic models for data validation
├── exceptions.py      # Custom exception classes
├── requirements.txt   # Project dependencies
└── README.md         # Project documentation
```

## Database Schema

The platform uses a comprehensive database schema including:

- **Users & User Types**: Flexible user management system
- **Properties & Listings**: Detailed property information with status tracking
- **Geographic Data**: Cities, municipalities, areas, and addresses
- **Realtor System**: Professional realtor accounts with licensing
- **Reviews & Ratings**: User feedback system
- **Agencies**: Real estate agency management
- **Favorites & Bids**: User interaction with listings

## Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd housing-data-platform
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration**
   Create a `.env` file in the project root:
   ```env
   DATABASE=your_database_name
   PASSWORD=your_database_password
   ```

5. **Database Setup**
   ```bash
   python db_setup.py
   ```

6. **Run the application**
   ```bash
   uvicorn app:app --reload
   ```

The API will be available at `http://localhost:8000` with interactive documentation at `http://localhost:8000/docs`.

## API Endpoints

### User Management
- `POST /create_user` - Create a new user
- `GET /get_user/{user_id}` - Retrieve user by ID
- `GET /all_users` - List all users
- `PUT /update_user/{user_id}` - Update user information
- `DELETE /delete_user/{user_id}` - Delete a user

### Housing Listings
- `POST /create_house_listing` - Create a new property listing
- `GET /get_house_listing/{listing_id}` - Retrieve listing by ID
- `GET /all_house_listings` - List all property listings
- `PUT /update_house_listing/{listing_id}` - Update listing information
- `DELETE /delete_house_listing/{listing_id}` - Delete a listing
- `GET /search_listings` - Search listings with filters

### Realtor Management
- `POST /create_realtor_user` - Create a new realtor account
- `GET /get_realtor_user/{realtor_id}` - Retrieve realtor by ID
- `GET /all_realtor_users` - List all realtors
- `PUT /update_realtor_user/{realtor_id}` - Update realtor information
- `DELETE /delete_realtor_user/{realtor_id}` - Delete a realtor

### Additional Features
- `POST /favorite_listing` - Add listing to user favorites

## Data Models

### User Schema
- Personal information (name, email, phone)
- User type classification
- Account creation tracking

### Listing Schema
- Property details (price, rooms, area, year built)
- Location information
- Status management (active, pending, sold)
- Viewing and availability dates

### Realtor Schema
- Professional information
- License number validation
- Performance metrics (ratings, median prices)
- Agency associations

## Key Features Implemented

1. **Comprehensive Error Handling**: Custom exceptions for different error scenarios
2. **Data Integrity**: Email and license number uniqueness validation
3. **Flexible Search**: Multi-criteria property search functionality
4. **Status Management**: Enum-based listing status tracking
5. **Relationship Management**: Proper foreign key relationships between entities
6. **Performance Optimization**: Efficient database queries with proper indexing

## Development Approach

This project demonstrates:
- Clean architecture with separation of concerns
- RESTful API design principles
- Comprehensive data validation
- Error handling best practices
- Database design and optimization
- Professional code organization

## Future Enhancements

Potential areas for expansion:
- Image upload and management for properties
- Advanced search with geographic filtering
- Real-time notifications for new listings
- Analytics dashboard for market trends
- Mobile API optimization
- Caching layer for improved performance

---

*This project showcases full-stack development capabilities with modern Python web frameworks and database management.*
