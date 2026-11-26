# 🚀 Deployment Guide - Kali Linux Cybersecurity Chatbot

This guide covers various deployment options for the Cybersecurity Chatbot, from local development to production environments.

## 📋 Deployment Options

1. **Local Development** - For testing and development
2. **Local Network** - For team/lab environments
3. **Cloud Deployment** - For remote access
4. **Docker Deployment** - For containerized environments

## 🏠 Local Development Deployment

### Quick Start

```bash
# Clone/navigate to project
cd KALI-Companion

# Set up environment
source venv/bin/activate
export GEMINI_API_KEY="your-api-key"

# Run development server
python run_app.py
```

**Access**: `http://localhost:5001`

### Development Configuration

```python
# run_app.py - Development settings
if __name__ == '__main__':
    app.run(
        host='127.0.0.1',  # Local only
        port=5001,
        debug=True,        # Enable debug mode
        threaded=True      # Handle multiple requests
    )
```

## 🌐 Local Network Deployment

### Configuration for LAN Access

```python
# run_app.py - Network accessible
if __name__ == '__main__':
    app.run(
        host='0.0.0.0',    # Accept connections from any IP
        port=5001,
        debug=False,       # Disable debug in network mode
        threaded=True
    )
```

### Firewall Configuration

```bash
# Ubuntu/Debian
sudo ufw allow 5001
sudo ufw reload

# Check firewall status
sudo ufw status

# Find your IP address
ip addr show | grep inet
```

### Network Security

```bash
# Create basic authentication (optional)
pip install flask-httpauth

# Restrict access by IP range
# Add to Flask app configuration
ALLOWED_IPS = ['192.168.1.0/24', '10.0.0.0/8']
```

## ☁️ Cloud Deployment

### Option 1: DigitalOcean Droplet

```bash
# Create Ubuntu 20.04 droplet
# SSH into the server
ssh root@your-server-ip

# Update system
apt update && apt upgrade -y

# Install Python and dependencies
apt install -y python3 python3-pip python3-venv nginx

# Clone your application
git clone <your-repo-url>
cd KALI-Companion

# Set up virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Set environment variables
echo 'export GEMINI_API_KEY="your-key"' >> ~/.bashrc
source ~/.bashrc
```

### Option 2: AWS EC2

```bash
# Launch EC2 instance (Ubuntu 20.04)
# Configure security group to allow port 5001

# Connect via SSH
ssh -i your-key.pem ubuntu@ec2-instance-ip

# Install dependencies
sudo apt update
sudo apt install -y python3 python3-pip python3-venv

# Deploy application (same as above)
```

### Production WSGI Server

```bash
# Install Gunicorn
pip install gunicorn

# Create Gunicorn configuration
# gunicorn.conf.py
bind = "0.0.0.0:5001"
workers = 4
worker_class = "sync"
worker_connections = 1000
timeout = 30
keepalive = 2
max_requests = 1000
max_requests_jitter = 100
```

```bash
# Run with Gunicorn
gunicorn -c gunicorn.conf.py run_app:app

# Or directly
gunicorn -w 4 -b 0.0.0.0:5001 run_app:app
```

### Nginx Reverse Proxy

```nginx
# /etc/nginx/sites-available/KALI-Companion
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/KALI-Companion /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### SSL/HTTPS with Let's Encrypt

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Get SSL certificate
sudo certbot --nginx -d your-domain.com

# Auto-renewal
sudo crontab -e
# Add: 0 12 * * * /usr/bin/certbot renew --quiet
```

## 🐳 Docker Deployment

### Dockerfile

```dockerfile
# Dockerfile
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    Konsole \
    xterm \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 5001

# Set environment variables
ENV FLASK_APP=run_app.py
ENV FLASK_ENV=production

# Run application
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5001", "run_app:app"]
```

### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  KALI-Companion:
    build: .
    ports:
      - "5001:5001"
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
    volumes:
      - ./data:/app/data
    restart: unless-stopped
    
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - KALI-Companion
    restart: unless-stopped
```

### Build and Run

```bash
# Build image
docker build -t KALI-Companion .

# Run container
docker run -d \
  --name chatbot \
  -p 5001:5001 \
  -e GEMINI_API_KEY="your-key" \
  KALI-Companion

# Using Docker Compose
docker-compose up -d
```

## 🔧 Production Configuration

### Environment Variables

```bash
# Create .env file (never commit to git)
GEMINI_API_KEY=your-actual-api-key
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///production.db
```

### Production Flask Configuration

```python
# config.py
import os

class ProductionConfig:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'fallback-secret-key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///app.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = False
    TESTING = False
    
    # Security headers
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
```

### Security Hardening

```python
# Add to Flask app
from flask_talisman import Talisman

# Enable security headers
Talisman(app, force_https=True)

# Rate limiting
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)
```

## 📊 Monitoring and Logging

### Application Logging

```python
# logging_config.py
import logging
from logging.handlers import RotatingFileHandler

def setup_logging(app):
    if not app.debug:
        file_handler = RotatingFileHandler(
            'logs/KALI-Companion.log',
            maxBytes=10240000,
            backupCount=10
        )
        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
        ))
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)
        app.logger.setLevel(logging.INFO)
```

### System Monitoring

```bash
# Install monitoring tools
sudo apt install htop iotop nethogs

# Monitor application
ps aux | grep python
netstat -tulpn | grep :5001

# Check logs
tail -f logs/KALI-Companion.log
journalctl -u KALI-Companion -f
```

## 🔄 Systemd Service

### Create Service File

```ini
# /etc/systemd/system/KALI-Companion.service
[Unit]
Description=Cybersecurity AI Powered Chatbot
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/KALI-Companion
Environment=PATH=/opt/KALI-Companion/venv/bin
Environment=GEMINI_API_KEY=your-api-key
ExecStart=/opt/KALI-Companion/venv/bin/gunicorn -w 4 -b 127.0.0.1:5001 run_app:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Manage Service

```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable and start service
sudo systemctl enable KALI-Companion
sudo systemctl start KALI-Companion

# Check status
sudo systemctl status KALI-Companion

# View logs
sudo journalctl -u KALI-Companion -f
```

## 🔒 Security Best Practices

### API Key Management

```bash
# Use environment variables
export GEMINI_API_KEY="$(cat /etc/secrets/gemini-key)"

# Set proper file permissions
sudo chmod 600 /etc/secrets/gemini-key
sudo chown root:root /etc/secrets/gemini-key
```

### Network Security

```bash
# Firewall rules
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow ssh
sudo ufw allow 80
sudo ufw allow 443
sudo ufw enable

# Fail2ban for SSH protection
sudo apt install fail2ban
```

### Application Security

```python
# Input validation
from flask_wtf.csrf import CSRFProtect
csrf = CSRFProtect(app)

# Content Security Policy
@app.after_request
def set_csp(response):
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    return response
```

## 📈 Scaling Considerations

### Horizontal Scaling

```yaml
# docker-compose.yml - Multiple instances
version: '3.8'
services:
  chatbot:
    build: .
    deploy:
      replicas: 3
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
      
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx-lb.conf:/etc/nginx/nginx.conf
```

### Load Balancer Configuration

```nginx
# nginx-lb.conf
upstream chatbot_backend {
    server chatbot_1:5001;
    server chatbot_2:5001;
    server chatbot_3:5001;
}

server {
    listen 80;
    location / {
        proxy_pass http://chatbot_backend;
    }
}
```

## 🔧 Maintenance

### Backup Strategy

```bash
# Database backup
sqlite3 src/database/app.db ".backup backup.db"

# Application backup
tar -czf chatbot-backup-$(date +%Y%m%d).tar.gz \
    --exclude=venv \
    --exclude=__pycache__ \
    KALI-Companion/
```

### Update Procedure

```bash
# 1. Backup current version
cp -r KALI-Companion KALI-Companion.backup

# 2. Pull updates
git pull origin main

# 3. Update dependencies
source venv/bin/activate
pip install -r requirements.txt

# 4. Restart service
sudo systemctl restart KALI-Companion
```

## 🚨 Troubleshooting

### Common Deployment Issues

1. **Port already in use**
   ```bash
   sudo netstat -tulpn | grep :5001
   sudo kill -9 <process_id>
   ```

2. **Permission denied**
   ```bash
   sudo chown -R www-data:www-data /opt/KALI-Companion
   sudo chmod +x run_app.py
   ```

3. **API key not found**
   ```bash
   echo $GEMINI_API_KEY
   sudo systemctl edit KALI-Companion
   # Add Environment=GEMINI_API_KEY=your-key
   ```

4. **Database connection error**
   ```bash
   # Check database permissions
   ls -la src/database/
   # Recreate database
   rm src/database/app.db
   python -c "from run_app import app, db; app.app_context().push(); db.create_all()"
   ```

---

**Deployment Complete! 🎉**

Your Cybersecurity Chatbot is now ready for production use. Remember to monitor logs, keep dependencies updated, and follow security best practices.

