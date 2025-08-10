#!/bin/bash

echo "🚀 Setting up BlogLab Django Backend..."
echo "=================================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8+ from https://python.org"
    exit 1
fi

# Check Python version
python_version=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Python 3.8+ is required, found $python_version"
    exit 1
fi

echo "✓ Python $python_version detected"
echo

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "❌ Failed to create virtual environment"
        exit 1
    fi
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

echo

# Activate virtual environment and install requirements
echo "📚 Installing dependencies..."
source venv/bin/activate
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "❌ Failed to install requirements"
    exit 1
fi
echo "✓ Dependencies installed"

echo

# Create .env file
if [ ! -f ".env" ]; then
    if [ -f "env.example" ]; then
        echo "🔧 Creating .env file..."
        cp env.example .env
        echo "✓ .env file created from env.example"
        echo "⚠️  Please edit .env file with your configuration"
    else
        echo "⚠️  env.example not found, please create .env manually"
    fi
else
    echo "✓ .env file already exists"
fi

echo

# Run migrations
echo "🗄️  Setting up database..."
python manage.py makemigrations
if [ $? -ne 0 ]; then
    echo "❌ Failed to create migrations"
    exit 1
fi

python manage.py migrate
if [ $? -ne 0 ]; then
    echo "❌ Failed to run migrations"
    exit 1
fi

echo "✓ Database setup completed"

echo
echo "🎉 Setup completed successfully!"
echo
echo "📋 Next steps:"
echo "1. Edit .env file with your configuration"
echo "2. Create a superuser: python manage.py createsuperuser"
echo "3. Run the server: python manage.py runserver"
echo "4. Access the API at: http://localhost:8000/api/"
echo "5. Access admin at: http://localhost:8000/admin/"
echo
echo "💡 To activate the virtual environment in the future:"
echo "   source venv/bin/activate"
echo 