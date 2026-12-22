# MedPlus Analytics

A professional healthcare analytics web application built with Python Flask, HTML, and SQL.

## Features

### Part 1 - Core Application (Completed)
- **Authentication System**: Login and registration with role-based access control
  - Roles: Admin, Hospital Staff, Analyst
- **Dashboard**: Modern, responsive healthcare dashboard with key statistics
- **Patient Management**: Full CRUD operations for patient records
- **Admission Management**: Track patient admissions with discharge management
- **Department Management**: Manage hospital departments
- **Doctor Management**: Track doctors, specializations, and assignments
- **Diagnosis Records**: Maintain patient diagnosis history with ICD-10 codes
- **Revenue Tracking**: Monitor hospital revenue and insurance claims
- **Patient Feedback**: Collect and view patient satisfaction data
- **Medical-themed Design**: Professional blue, white, and green color scheme

### Part 2 - Healthcare Data Analytics (Coming Soon)
- Patient statistics and demographics
- Admission trends analysis
- Department performance metrics
- Revenue analytics and forecasting
- Patient satisfaction reports

### Part 3 - Power BI Integration (Coming Soon)
- Direct Power BI dashboard integration
- Real-time data synchronization
- Advanced visualization capabilities

## Project Structure

```
healthcare/
├── app.py                      # Flask application entry point
├── seed_data.py                # Database seeding script
├── requirements.txt            # Python dependencies
├── backend/
│   ├── config/
│   │   └── config.py          # Application configuration
│   ├── models/
│   │   └── models.py          # SQLAlchemy database models
│   └── routes/
│       └── routes.py          # Flask route handlers
├── templates/                  # HTML templates
│   ├── base.html              # Base template
│   ├── dashboard_layout.html  # Dashboard layout with sidebar
│   ├── login.html             # Login page
│   ├── register.html          # Registration page
│   ├── dashboard.html         # Main dashboard
│   ├── patients.html          # Patient list
│   ├── patient_form.html      # Patient add/edit form
│   ├── patient_detail.html    # Patient details view
│   ├── admissions.html        # Admission list
│   ├── admission_form.html    # Admission add/edit form
│   ├── departments.html       # Department list
│   ├── department_form.html   # Department add/edit form
│   ├── doctors.html           # Doctor list
│   ├── doctor_form.html       # Doctor add/edit form
│   ├── diagnosis.html         # Diagnosis list
│   ├── diagnosis_form.html    # Diagnosis add/edit form
│   ├── revenue.html           # Revenue records
│   ├── revenue_form.html      # Revenue add form
│   ├── feedback.html          # Patient feedback
│   ├── overview.html          # Hospital overview
│   └── reports.html           # Reports page (placeholder)
├── static/
│   ├── css/
│   │   └── style.css          # Medical-themed styles
│   ├── js/
│   │   └── main.js            # JavaScript functionality
│   └── images/                # Static images
└── database/                  # Database files directory
```

## Database Schema

### Tables
- **users**: Authentication and role management
- **patients**: Patient demographic and contact information
- **departments**: Hospital departments
- **doctors**: Doctor profiles and specializations
- **admissions**: Patient admission records
- **diagnoses**: Patient diagnosis history with ICD-10 codes
- **patient_feedback**: Patient satisfaction ratings and comments
- **revenue**: Financial records and insurance claims

## Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize the database with sample data:**
   ```bash
   python seed_data.py
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Access the application:**
   Open your browser and navigate to `http://127.0.0.1:5000`

## Demo Credentials

The seed script creates the following demo accounts:

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | password123 |
| Hospital Staff | staff1 | password123 |
| Analyst | analyst1 | password123 |

## Usage

### Login
1. Navigate to the login page
2. Enter your username and password
3. Click "Sign In"

### Dashboard
The dashboard displays:
- Total patients count
- Active admissions
- Total doctors
- Number of departments
- Total revenue
- Recent admissions
- Quick action buttons

### Navigation
Use the sidebar to navigate between:
- Dashboard
- Hospital Overview
- Patients
- Admissions
- Departments
- Doctors
- Diagnosis
- Revenue
- Patient Feedback
- Reports

### CRUD Operations
- **Add**: Click the "Add" button on any list page
- **View**: Click on a record name or the eye icon
- **Edit**: Click the edit (pencil) icon
- **Delete**: Click the delete (trash) icon (with confirmation)

## Technology Stack

- **Backend**: Python Flask
- **Database**: SQLite (SQLAlchemy ORM)
- **Frontend**: HTML5, CSS3, JavaScript
- **Authentication**: Flask-Login
- **Icons**: Font Awesome

## Future Enhancements

### Part 2 - Healthcare Data Analytics
- Statistical analysis modules
- Trend visualization
- Custom report generation
- Data export functionality

### Part 3 - Power BI Integration
- Power BI REST API integration
- Real-time data streaming
- Custom dashboard templates
- Scheduled report generation

## Development Notes

- The application uses SQLite for simplicity but can be easily switched to PostgreSQL or MySQL
- Passwords are hashed using Werkzeug's security functions
- The code is modular to support future enhancements
- All forms include client-side validation
- Responsive design works on desktop, tablet, and mobile devices

## License

This project is for educational and demonstration purposes.
