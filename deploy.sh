#!/bin/bash
# Deployment script for Tragedy Looper

echo "🚀 Starting Tragedy Looper deployment..."

# Update system packages
echo "📦 Updating system packages..."
sudo apt update
sudo apt upgrade -y

# Install Python and pip
echo "🐍 Installing Python and pip..."
sudo apt install -y python3 python3-pip python3-venv

# Install Nginx
echo "🌐 Installing Nginx..."
sudo apt install -y nginx

# Install Gunicorn
echo "🔧 Installing Gunicorn..."
pip3 install gunicorn

# Create application directory
echo "📁 Setting up application directory..."
sudo mkdir -p /var/www/tragedy-looper
sudo chown $USER:$USER /var/www/tragedy-looper

# Copy application files
echo "📋 Copying application files..."
cp -r . /var/www/tragedy-looper/

# Set up virtual environment
echo "🔧 Setting up Python virtual environment..."
cd /var/www/tragedy-looper
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt

# Create database
echo "🗄️ Setting up database..."
python -c "from app.database import create_tables, initialize_character_database; create_tables(); initialize_character_database()"

# Set up Gunicorn service
echo "🔧 Setting up Gunicorn service..."
sudo tee /etc/systemd/system/tragedy-looper.service > /dev/null <<EOF
[Unit]
Description=Tragedy Looper Gunicorn daemon
After=network.target

[Service]
User=$USER
Group=www-data
WorkingDirectory=/var/www/tragedy-looper
Environment="PATH=/var/www/tragedy-looper/venv/bin"
ExecStart=/var/www/tragedy-looper/venv/bin/gunicorn --workers 3 --bind unix:/var/www/tragedy-looper/tragedy-looper.sock wsgi:application

[Install]
WantedBy=multi-user.target
EOF

# Set up Nginx configuration
echo "🌐 Setting up Nginx configuration..."
sudo tee /etc/nginx/sites-available/tragedy-looper > /dev/null <<EOF
server {
    listen 80;
    server_name your-domain.com;  # Replace with your actual domain

    location / {
        include proxy_params;
        proxy_pass http://unix:/var/www/tragedy-looper/tragedy-looper.sock;
    }

    location /static {
        alias /var/www/tragedy-looper/static;
    }
}
EOF

# Enable the site
echo "🔗 Enabling Nginx site..."
sudo ln -s /etc/nginx/sites-available/tragedy-looper /etc/nginx/sites-enabled
sudo rm -f /etc/nginx/sites-enabled/default

# Test Nginx configuration
echo "✅ Testing Nginx configuration..."
sudo nginx -t

# Start services
echo "🚀 Starting services..."
sudo systemctl start tragedy-looper
sudo systemctl enable tragedy-looper
sudo systemctl restart nginx

echo "🎉 Deployment complete!"
echo "📝 Next steps:"
echo "1. Replace 'your-domain.com' in Nginx config with your actual domain"
echo "2. Set up SSL certificate with Let's Encrypt"
echo "3. Configure firewall if needed"
echo "4. Test your application at http://your-domain.com" 