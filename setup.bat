@echo off
echo 🚀 Setting up BlogLab Django Backend...
echo ==================================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo ✓ Python detected
echo.

REM Create virtual environment
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Failed to create virtual environment
        pause
        exit /b 1
    )
    echo ✓ Virtual environment created
) else (
    echo ✓ Virtual environment already exists
)

echo.

REM Activate virtual environment and install requirements
echo 📚 Installing dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install requirements
    pause
    exit /b 1
)
echo ✓ Dependencies installed

echo.

REM Create .env file
if not exist ".env" (
    if exist "env.example" (
        echo 🔧 Creating .env file...
        copy env.example .env >nul
        echo ✓ .env file created from env.example
        echo ⚠️  Please edit .env file with your configuration
    ) else (
        echo ⚠️  env.example not found, please create .env manually
    )
) else (
    echo ✓ .env file already exists
)

echo.

REM Run migrations
echo 🗄️  Setting up database...
python manage.py makemigrations
if errorlevel 1 (
    echo ❌ Failed to create migrations
    pause
    exit /b 1
)

python manage.py migrate
if errorlevel 1 (
    echo ❌ Failed to run migrations
    pause
    exit /b 1
)

echo ✓ Database setup completed

echo.
echo 🎉 Setup completed successfully!
echo.
echo 📋 Next steps:
echo 1. Edit .env file with your configuration
echo 2. Create a superuser: python manage.py createsuperuser
echo 3. Run the server: python manage.py runserver
echo 4. Access the API at: http://localhost:8000/api/
echo 5. Access admin at: http://localhost:8000/admin/
echo.
echo 💡 To activate the virtual environment in the future:
echo    venv\Scripts\activate.bat
echo.
pause 