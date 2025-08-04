# Tragedy Looper Deployment Guide

## 🚀 Server Deployment Options

### Option 1: Ubuntu/Debian Server (Recommended)

#### Prerequisites
- Ubuntu 20.04+ or Debian 11+
- Root or sudo access
- Domain name (optional but recommended)

#### Step-by-Step Deployment

1. **Connect to your server**
   ```bash
   ssh username@your-server-ip
   ```

2. **Update system and install dependencies**
   ```bash
   sudo apt update && sudo apt upgrade -y
   sudo apt install -y python3 python3-pip python3-venv nginx git
   ```

3. **Clone or upload your project**
   ```bash
   # Option A: If using Git
   git clone https://github.com/your-username/tragedy-looper.git
   cd tragedy-looper
   
   # Option B: Upload files manually via SFTP/SCP
   ```

4. **Set up Python environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   pip install gunicorn
   ```

5. **Initialize database**
   ```bash
   python -c "from app.database import create_tables, initialize_character_database; create_tables(); initialize_character_database()"
   ```

6. **Create Gunicorn service**
   ```bash
   sudo nano /etc/systemd/system/tragedy-looper.service
   ```
   
   Add this content:
   ```ini
   [Unit]
   Description=Tragedy Looper Gunicorn daemon
   After=network.target

   [Service]
   User=your-username
   Group=www-data
   WorkingDirectory=/path/to/tragedy-looper
   Environment="PATH=/path/to/tragedy-looper/venv/bin"
   ExecStart=/path/to/tragedy-looper/venv/bin/gunicorn --workers 3 --bind unix:/path/to/tragedy-looper/tragedy-looper.sock wsgi:application

   [Install]
   WantedBy=multi-user.target
   ```

7. **Configure Nginx**
   ```bash
   sudo nano /etc/nginx/sites-available/tragedy-looper
   ```
   
   Add this content:
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;  # Replace with your domain

       location / {
           include proxy_params;
           proxy_pass http://unix:/path/to/tragedy-looper/tragedy-looper.sock;
       }

       location /static {
           alias /path/to/tragedy-looper/static;
       }
   }
   ```

8. **Enable the site**
   ```bash
   sudo ln -s /etc/nginx/sites-available/tragedy-looper /etc/nginx/sites-enabled
   sudo rm -f /etc/nginx/sites-enabled/default
   sudo nginx -t
   ```

9. **Start services**
   ```bash
   sudo systemctl start tragedy-looper
   sudo systemctl enable tragedy-looper
   sudo systemctl restart nginx
   ```

### Option 2: CentOS/RHEL Server

#### Prerequisites
- CentOS 8+ or RHEL 8+
- Root or sudo access

#### Deployment Steps

1. **Install dependencies**
   ```bash
   sudo yum update -y
   sudo yum install -y python3 python3-pip nginx git
   ```

2. **Follow steps 3-9 from Ubuntu deployment above**

### Option 3: Windows Server

#### Prerequisites
- Windows Server 2019+
- IIS installed

#### Deployment Steps

1. **Install Python**
   - Download Python from python.org
   - Install with "Add to PATH" option

2. **Set up project**
   ```cmd
   cd C:\inetpub\wwwroot
   mkdir tragedy-looper
   # Copy your project files here
   cd tragedy-looper
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure IIS with FastCGI**
   - Install URL Rewrite module
   - Configure web.config (see below)

4. **Create web.config**
   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <configuration>
       <system.webServer>
           <handlers>
               <add name="Python FastCGI" path="*" verb="*" modules="FastCgiModule" scriptProcessor="C:\path\to\venv\Scripts\python.exe|C:\path\to\venv\Lib\site-packages\wfastcgi.py" resourceType="Unspecified" requireAccess="Script" />
           </handlers>
       </system.webServer>
   </configuration>
   ```

## 🔧 Configuration Files

### Environment Variables
Create a `.env` file:
```env
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///tragedy_looper.db
```

### Production Settings
Update `app/__init__.py`:
```python
# Add production configuration
if os.environ.get('FLASK_ENV') == 'production':
    app.config['DEBUG'] = False
    app.config['TESTING'] = False
```

## 🔒 Security Considerations

1. **Firewall Configuration**
   ```bash
   sudo ufw allow 22    # SSH
   sudo ufw allow 80     # HTTP
   sudo ufw allow 443    # HTTPS
   sudo ufw enable
   ```

2. **SSL Certificate (Let's Encrypt)**
   ```bash
   sudo apt install certbot python3-certbot-nginx
   sudo certbot --nginx -d your-domain.com
   ```

3. **Database Security**
   - Use environment variables for sensitive data
   - Consider using PostgreSQL for production
   - Regular backups

## 📊 Monitoring

1. **Log monitoring**
   ```bash
   sudo journalctl -u tragedy-looper -f
   sudo tail -f /var/log/nginx/access.log
   ```

2. **Performance monitoring**
   - Install htop: `sudo apt install htop`
   - Monitor disk space: `df -h`
   - Monitor memory: `free -h`

## 🚨 Troubleshooting

### Common Issues

1. **Permission denied**
   ```bash
   sudo chown -R www-data:www-data /path/to/tragedy-looper
   sudo chmod -R 755 /path/to/tragedy-looper
   ```

2. **Port already in use**
   ```bash
   sudo netstat -tlnp | grep :80
   sudo systemctl stop apache2  # If Apache is running
   ```

3. **Database errors**
   ```bash
   # Check database file permissions
   ls -la tragedy_looper.db
   # Recreate database if needed
   python -c "from app.database import create_tables, initialize_character_database; create_tables(); initialize_character_database()"
   ```

### Service Management

```bash
# Check service status
sudo systemctl status tragedy-looper
sudo systemctl status nginx

# Restart services
sudo systemctl restart tragedy-looper
sudo systemctl restart nginx

# View logs
sudo journalctl -u tragedy-looper -f
```

## 📝 Post-Deployment Checklist

- [ ] Application accessible via domain/IP
- [ ] Static files loading correctly
- [ ] Database working properly
- [ ] SSL certificate installed (if using domain)
- [ ] Firewall configured
- [ ] Monitoring set up
- [ ] Backups configured
- [ ] Error logging working

## 🆘 Support

If you encounter issues:
1. Check service logs: `sudo journalctl -u tragedy-looper -f`
2. Check Nginx logs: `sudo tail -f /var/log/nginx/error.log`
3. Verify file permissions
4. Test database connection
5. Check firewall settings 