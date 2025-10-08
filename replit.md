# VEMU Fee Management System

## Overview
A comprehensive Flask-based web application for managing educational institution fees, student records, transactions, and complaints. The system includes student and employee portals with authentication, transaction verification, and administrative features.

## Current State (October 7, 2025)
- **Status**: Running and operational in Replit
- **Database**: PostgreSQL (Replit's built-in database)
- **Port**: 5000
- **Environment**: Development

## Project Architecture

### Technology Stack
- **Backend**: Flask 2.3.3 (Python web framework)
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Migrations**: Flask-Migrate (Alembic)
- **Security**: Werkzeug password hashing
- **Frontend**: HTML templates with CSS
- **API**: RESTful JSON endpoints

### Key Components
- `main.py` - Main Flask application with routes and business logic
- `config.py` - Environment-based configuration (refactored for security)
- `wsgi.py` - Production WSGI entry point
- `templates/` - HTML templates for UI
- `static/` - CSS and images
- `instance/` - SQLite database storage (if used)
- `logs/` - Application logs

### Database Models
1. **User** - Employee/admin authentication and roles
2. **Student** - Student information and fee records
3. **Transaction** - Fee payment transactions with verification
4. **Complaint** - Student complaints and responses

## Recent Changes (October 7, 2025)

### Security Improvements
- Removed hardcoded database credentials from config.py
- Configured to use environment variables for sensitive data
- Updated SECRET_KEY to use environment variable with secure fallback
- Student default password now configurable via environment

### Replit Setup
- Installed Python 3.11 and all dependencies
- Configured workflow to run on port 5000
- Created .gitignore for Python project
- Database automatically initialized with default users

## Default Credentials

### Admin User
- Email: admin@example.com
- Password: admin123
- Role: admin

### Demo Employee
- Email: vemuit@gmail.com
- Password: vemuit@2008
- Role: employee

### Student Login
- Password: vemuit@2008 (for all students)

## User Feature Requests (Pending Implementation)

### Employee Portal Enhancements
1. **Bulk Student Registration**
   - Upload CSV/Excel for multiple students
   - Auto-generate roll numbers
   - Send email notifications to students
   - Additional student fields needed:
     - Aadhar numbers (student, mother, father)
     - Admission number (for freshers)
     - Reference member/staff
     - Contact information

2. **Fee Management**
   - Set actual fees during registration
   - Don't require receipt/payment info on registration
   - Track fee due dates with announcements
   - Fine calculation system
   - Reference-based student grouping

3. **Enhanced Complaints System**
   - File upload capability for proof
   - Maintain existing subject/description
   - Keep current CSS styling

4. **Downloadable Forms**
   - Real-time date/time stamps
   - Various form templates

### Technical Requirements
- Email integration for student notifications
- File upload handling for bulk registration and complaints
- Date/time tracking for forms
- Reference tracking and reporting

## API Endpoints

### Authentication
- POST `/api/student/auth` - Student login
- POST `/api/employee/auth` - Employee login
- POST `/api/employee/register` - Employee registration
- GET `/api/logout` - Logout

### Student Operations
- POST `/api/student/submit-transaction` - Submit fee payment
- GET `/api/student/payment-details/<roll_number>` - Payment details
- POST `/api/student/complaint` - Submit complaint
- GET `/api/student/transactions/<roll_number>` - Transaction history
- GET `/api/student/complaints/<roll_number>` - Complaint history

### Employee Operations
- POST `/api/verify-transaction` - Verify/reject transactions
- GET `/api/students/list` - Get all students
- POST `/api/students/filter` - Filter students
- POST `/api/student/save` - Save student data

## Environment Variables
- `FLASK_ENV` - Environment (development/production)
- `SECRET_KEY` - Flask secret key for sessions
- `DATABASE_URL` - PostgreSQL connection string (auto-configured in Replit)
- `USE_SQLITE` - Set to 'true' to use SQLite instead
- `STUDENT_DEFAULT_PASSWORD` - Default password for student login

## Development Notes
- Database uses PostgreSQL in Replit (automatic)
- Application logs stored in `logs/app.log`
- Debug mode enabled in development
- Auto-restart on code changes (Flask debug mode)

## Deployment
- Configured for Replit deployment
- Uses gunicorn in production
- Database migrations handled via Flask-Migrate
- Workflow configured for automatic startup
