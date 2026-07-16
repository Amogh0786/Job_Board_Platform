# Job Board Platform

This is a backend for a Job Board Platform built using Django and Django REST Framework.

## Features
- **User Roles**: Employer and Candidate profiles.
- **Job Listings**: Employers can post, edit, and delete job listings.
- **Search & Filtering**: Candidates can search jobs by title, description, and filter by location.
- **Applications**: Candidates can upload resumes and apply to jobs. Employers can view and update the status of applications.
- **Admin Panel**: Built-in Django admin interface for user management and reporting.

## Setup Instructions

1. **Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate # On Windows: .\venv\Scripts\activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Database Migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create Superuser** (for Admin Panel access):
   ```bash
   python manage.py createsuperuser
   ```

5. **Run Development Server**:
   ```bash
   python manage.py runserver
   ```
