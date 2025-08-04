# 🚀 Tragedy Looper Deployment Checklist

## 📋 Pre-Deployment Checklist

### Server Requirements
- [ ] **Server Type**: Ubuntu/Debian (recommended) / CentOS / Windows
- [ ] **Access**: SSH access with sudo privileges
- [ ] **Domain**: Optional but recommended for SSL
- [ ] **Resources**: Minimum 1GB RAM, 10GB storage

### Project Files
- [ ] **Requirements.txt**: ✅ Created
- [ ] **WSGI.py**: ✅ Created
- [ ] **Database**: ✅ SQLite configured
- [ ] **Static Files**: ✅ Images and assets ready
- [ ] **Environment Variables**: Configured for production

## 🔧 Server Setup

### 1. Initial Server Access
- [ ] SSH into server: `ssh username@your-server-ip`
- [ ] Update system: `sudo apt update && sudo apt upgrade -y`
- [ ] Install dependencies: `sudo apt install -y python3 python3-pip python3-venv nginx git`

### 2. Project Upload
- [ ] **Option A**: Git clone (if using Git)
  ```bash
  git clone https://github.com/your-username/tragedy-looper.git
  cd tragedy-looper
  ```
- [ ] **Option B**: Upload files manually via SFTP/SCP
- [ ] Verify all files are present

### 3. Python Environment
- [ ] Create virtual environment: `python3 -m venv venv`
- [ ] Activate environment: `source venv/bin/activate`
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Install Gunicorn: `pip install gunicorn`

### 4. Database Setup
- [ ] Initialize database: 
  ```bash
  python -c "from app.database import create_tables, initialize_character_database; create_tables(); initialize_character_database()"
  ```
- [ ] Verify database file exists: `ls -la tragedy_looper.db`

## 🌐 Web Server Configuration

### 5. Gunicorn Service
- [ ] Create service file: `sudo nano /etc/systemd/system/tragedy-looper.service`
- [ ] Add service configuration (see deploy_manual.md)
- [ ] Test service configuration: `sudo systemctl daemon-reload`
- [ ] Start service: `sudo systemctl start tragedy-looper`
- [ ] Enable service: `sudo systemctl enable tragedy-looper`
- [ ] Check status: `sudo systemctl status tragedy-looper`

### 6. Nginx Configuration
- [ ] Create site config: `sudo nano /etc/nginx/sites-available/tragedy-looper`
- [ ] Add Nginx configuration (see deploy_manual.md)
- [ ] Enable site: `sudo ln -s /etc/nginx/sites-available/tragedy-looper /etc/nginx/sites-enabled`
- [ ] Remove default site: `sudo rm -f /etc/nginx/sites-enabled/default`
- [ ] Test Nginx config: `sudo nginx -t`
- [ ] Restart Nginx: `sudo systemctl restart nginx`

## 🔒 Security Setup

### 7. Firewall Configuration
- [ ] Allow SSH: `sudo ufw allow 22`
- [ ] Allow HTTP: `sudo ufw allow 80`
- [ ] Allow HTTPS: `sudo ufw allow 443`
- [ ] Enable firewall: `sudo ufw enable`
- [ ] Check status: `sudo ufw status`

### 8. SSL Certificate (Optional but Recommended)
- [ ] Install Certbot: `sudo apt install certbot python3-certbot-nginx`
- [ ] Get SSL certificate: `sudo certbot --nginx -d your-domain.com`
- [ ] Test auto-renewal: `sudo certbot renew --dry-run`

## 📊 Monitoring & Maintenance

### 9. Log Monitoring
- [ ] Check application logs: `sudo journalctl -u tragedy-looper -f`
- [ ] Check Nginx logs: `sudo tail -f /var/log/nginx/access.log`
- [ ] Check error logs: `sudo tail -f /var/log/nginx/error.log`

### 10. Performance Monitoring
- [ ] Install monitoring tools: `sudo apt install htop`
- [ ] Monitor system resources: `htop`
- [ ] Check disk space: `df -h`
- [ ] Check memory usage: `free -h`

## 🧪 Testing

### 11. Application Testing
- [ ] **Homepage**: Access http://your-domain.com or http://your-server-ip
- [ ] **Cards Page**: Test http://your-domain.com/cards
- [ ] **Game Page**: Test http://your-domain.com/game
- [ ] **Static Files**: Verify images load correctly
- [ ] **Database**: Check if character cards display properly
- [ ] **API Endpoints**: Test game functionality

### 12. Performance Testing
- [ ] **Load Testing**: Test with multiple users
- [ ] **Response Time**: Check page load speeds
- [ ] **Memory Usage**: Monitor under load
- [ ] **Database Performance**: Check query times

## 🚨 Troubleshooting

### Common Issues & Solutions

#### Issue: Permission Denied
```bash
sudo chown -R www-data:www-data /path/to/tragedy-looper
sudo chmod -R 755 /path/to/tragedy-looper
```

#### Issue: Port Already in Use
```bash
sudo netstat -tlnp | grep :80
sudo systemctl stop apache2  # If Apache is running
```

#### Issue: Database Errors
```bash
# Check database file permissions
ls -la tragedy_looper.db
# Recreate database if needed
python -c "from app.database import create_tables, initialize_character_database; create_tables(); initialize_character_database()"
```

#### Issue: Static Files Not Loading
```bash
# Check Nginx configuration
sudo nginx -t
# Check file permissions
ls -la /path/to/tragedy-looper/static/
```

## 📝 Post-Deployment Verification

### Final Checklist
- [ ] **Application Accessible**: Can access via domain/IP
- [ ] **Static Files Loading**: Images and CSS load correctly
- [ ] **Database Working**: Character cards display properly
- [ ] **SSL Certificate**: HTTPS working (if configured)
- [ ] **Firewall Active**: Only necessary ports open
- [ ] **Services Running**: Gunicorn and Nginx active
- [ ] **Logs Clean**: No critical errors in logs
- [ ] **Performance Good**: Pages load quickly
- [ ] **Backups Configured**: Database and files backed up

### Maintenance Tasks
- [ ] **Regular Updates**: Schedule system updates
- [ ] **Log Rotation**: Configure log rotation
- [ ] **Backup Schedule**: Set up automated backups
- [ ] **Monitoring Alerts**: Configure monitoring alerts
- [ ] **Security Updates**: Keep packages updated

## 🆘 Emergency Procedures

### Service Restart
```bash
sudo systemctl restart tragedy-looper
sudo systemctl restart nginx
```

### Complete Redeployment
```bash
# Stop services
sudo systemctl stop tragedy-looper
sudo systemctl stop nginx

# Update code
git pull origin main  # or upload new files

# Restart services
sudo systemctl start tragedy-looper
sudo systemctl start nginx
```

### Database Recovery
```bash
# Backup current database
cp tragedy_looper.db tragedy_looper.db.backup

# Recreate database
python -c "from app.database import create_tables, initialize_character_database; create_tables(); initialize_character_database()"
```

## 📞 Support Information

- **Application Logs**: `sudo journalctl -u tragedy-looper -f`
- **Nginx Logs**: `sudo tail -f /var/log/nginx/error.log`
- **System Status**: `sudo systemctl status tragedy-looper`
- **Service Management**: `sudo systemctl start/stop/restart tragedy-looper`

---

**🎉 Congratulations! Your Tragedy Looper application is now live!**

**🌐 Your application should be accessible at:**
- **HTTP**: http://your-domain.com or http://your-server-ip
- **HTTPS**: https://your-domain.com (if SSL configured)

**📊 Monitor your application regularly and keep it updated!** 