# BlogLab Django Backend

A Django REST API backend for the BlogLab application.

## Features

- **User Authentication**: JWT-based authentication with registration, login, and profile management
- **Blog Management**: Create, read, update, delete blogs with image support
- **User Profiles**: Custom user model with extended profile fields
- **Search & Filtering**: Advanced search and filtering capabilities
- **Image Uploads**: Support for blog images and user avatars
- **RESTful API**: Clean, RESTful API design with Django REST Framework

## Setup Instructions

### Prerequisites

- Python 3.8+
- pip
- virtualenv (recommended)

### Installation

1. **Clone the repository and navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

5. **Run database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser (optional):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout
- `GET /api/auth/profile/` - Get current user profile
- `PUT /api/auth/profile/update/` - Update current user profile

### Blogs
- `GET /api/blogs/` - List all published blogs
- `GET /api/blogs/{id}/` - Get blog details
- `POST /api/blogs/create/` - Create new blog
- `PUT /api/blogs/{id}/update/` - Update blog
- `DELETE /api/blogs/{id}/delete/` - Delete blog
- `POST /api/blogs/{id}/like/` - Like/unlike blog
- `GET /api/blogs/{id}/stats/` - Get blog statistics
- `GET /api/blogs/user/{user_id}/` - Get user's blogs
- `GET /api/blogs/my/` - Get current user's blogs

### Users
- `GET /api/users/{user_id}/` - Get user profile

## Environment Variables

- `SECRET_KEY`: Django secret key
- `DEBUG`: Debug mode (True/False)
- `ALLOWED_HOSTS`: Comma-separated list of allowed hosts
- `DATABASE_URL`: Database connection string (optional)

## Database

The application uses SQLite by default for development. For production, it's recommended to use PostgreSQL.

## Admin Interface

Access the Django admin interface at `http://localhost:8000/admin/` after creating a superuser.

## Development

### Running Tests
```bash
python manage.py test
```

### Code Quality
```bash
# Install pre-commit hooks
pip install pre-commit
pre-commit install
```

## Production Deployment

1. Set `DEBUG=False` in production
2. Use a production database (PostgreSQL recommended)
3. Configure proper CORS settings
4. Set up static and media file serving
5. Use environment variables for sensitive data
6. Configure proper logging

## License

This project is licensed under the MIT License. 