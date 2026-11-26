# 🐧 Kali Linux Setup Guide for Cybersecurity Chatbot

This guide provides step-by-step instructions for setting up the Cybersecurity Chatbot on a fresh Kali Linux installation.

## 📋 System Requirements

- **OS**: Kali Linux 2023.1 or newer (also works on Ubuntu/Debian)
- **RAM**: Minimum 2GB, recommended 4GB+
- **Storage**: At least 1GB free space
- **Network**: Internet connection for API access
- **Display**: GUI environment for terminal windows

## 🔧 Pre-Installation Setup

### 1. Update System Packages

```bash
# Update package lists
sudo apt update

# Upgrade existing packages
sudo apt upgrade -y

# Install essential development tools
sudo apt install -y build-essential curl wget git
```

### 2. Install Python and Dependencies

```bash
# Install Python 3 and pip (usually pre-installed on Kali)
sudo apt install -y python3 python3-pip python3-venv

# Verify installation
python3 --version
pip3 --version
```

### 3. Install Terminal Emulators (if needed)

```bash
# Install additional terminal emulators for better compatibility
sudo apt install -y konsole

# Verify terminal availability
which konsole
```

## 🚀 Application Installation

### Step 1: Download the Application

```bash
# Navigate to your preferred directory
cd /home/kali/Desktop

# If you have the source code, extract it
# Otherwise, create the directory structure manually
mkdir KALI-Companion
cd KALI-Companion
```

### Step 2: Set Up Python Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Verify activation (prompt should show (venv))
which python3
```

### Step 3: Install Python Dependencies

```bash
# Install required packages
pip install flask google-generativeai

# Or if you have requirements.txt
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

```bash
# Create environment configuration
nano ~/.bashrc

# Add the following line at the end:
export GEMINI_API_KEY="your-actual-api-key-here"

# Reload bash configuration
source ~/.bashrc

# Verify the variable is set
echo $GEMINI_API_KEY
```

### Step 5: Set Up Application Files

using git:
cd prefered-directory
git clone https://github.com/ahmad65140/KALI-Companion.git


If you don't have the source files, create the basic structure:

```bash
# Create directory structure
mkdir -p src/{routes,utils,static,translations}

# Create main application files
touch src/main.py
touch src/routes/chatbot.py
touch src/routes/user.py
touch src/models/user.py
touch src/utils/terminal_executor.py
touch src/static/index.html
touch run_app.py
...........
```

## 🔑 Gemini API Key Setup

### Option 1: Google AI Studio (Recommended)

1. **Visit Google AI Studio**
   - Go to [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)
   - Sign in with your Google account

2. **Create API Key**
   - Click "Create API Key"
   - Choose "Create API key in new project" or select existing project
   - Copy the generated key

3. **Set Environment Variable**
   ```bash
   # Temporary (current session only)
   export GEMINI_API_KEY="your-copied-api-key"
   
   # Permanent (add to ~/.bashrc)
   echo 'export GEMINI_API_KEY="your-copied-api-key"' >> ~/.bashrc
   source ~/.bashrc
   ```

### Option 2: Google Cloud Console

1. **Enable Generative AI API**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create or select a project
   - Enable the "Generative Language API"

2. **Create Service Account**
   - Go to IAM & Admin > Service Accounts
   - Create new service account
   - Download JSON key file

3. **Set Credentials**
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/service-account-key.json"
   ```

## 🏃‍♂️ Running the Application

### Start the Application

```bash
# Navigate to application directory
cd /path/to/KALI-Companion

# Activate virtual environment
source venv/bin/activate

# Start the application
python3 run_app.py
```

### Verify Installation

```bash
# Test API endpoints
curl http://localhost:5001/api/tools

# Run the demo test
python test_demo.py
```

### Access the Web Interface

1. Open your web browser
2. Navigate to `http://localhost:5001`
3. You should see the cybersecurity chatbot interface

## 🔍 Verification Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] All dependencies installed successfully
- [ ] Gemini API key configured
- [ ] Terminal emulators available
- [ ] Flask application starts without errors
- [ ] Web interface loads correctly
- [ ] API endpoints respond properly

## 🐛 Common Issues and Solutions

### Issue 1: "Command not found: python"

**Solution:**
```bash
# Use python3 explicitly
python3 run_app.py

# Or create an alias
echo 'alias python=python3' >> ~/.bashrc
source ~/.bashrc
```

### Issue 2: "Permission denied" for pip install

**Solution:**
```bash
# Use --user flag
pip3 install --user package_name

# Or use virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate
pip install package_name
```

### Issue 3: "No module named 'flask'"

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Install Flask
pip install flask

# Verify installation
python -c "import flask; print(flask.__version__)"
```

### Issue 4: "Address already in use"

**Solution:**
```bash
# Find process using port 5001
sudo netstat -tulpn | grep :5001

# Kill the process
sudo kill -9 <process_id>

# Or use different port
python3 run_app.py --port 5002
```

### Issue 5: "API key not valid"

**Solution:**
```bash
# Check if environment variable is set
echo $GEMINI_API_KEY

# Verify API key format (should be long alphanumeric string)
# Re-generate key if necessary from Google AI Studio
```

### Issue 6: "No GUI terminal available"

**Solution:**
```bash
# Install konsole terminal
sudo apt install konsole

# Verify installation
which konsole
```

## 🔒 Security Considerations

### Firewall Configuration

```bash
# Allow local access only (default)
sudo ufw allow from 127.0.0.1 to any port 5001

# For network access (be cautious)
sudo ufw allow 5001
```

### API Key Security

```bash
# Set proper permissions for config files
chmod 600 ~/.bashrc

# Never commit API keys to version control
echo "*.env" >> .gitignore
echo "config.py" >> .gitignore
```

### Tool Usage Guidelines

- Always run with minimal necessary privileges
- Use dedicated testing environments
- Obtain proper authorization before scanning
- Follow responsible disclosure practices

## 📊 Performance Optimization

### System Resources

```bash
# Monitor resource usage
htop

# Check disk space
df -h

# Monitor network usage
iftop
```

### Application Tuning

```bash
# Use production WSGI server for better performance
pip install gunicorn
gunicorn -w 4 -b 127.0.0.1:5001 run_app:app
```

## 🔄 Maintenance

### Regular Updates

```bash
# Update system packages
sudo apt update && sudo apt upgrade

# Update Python packages
pip list --outdated
pip install --upgrade package_name
```

### Backup Configuration

```bash
# Backup environment variables
cp ~/.bashrc ~/.bashrc.backup

# Backup application data
tar -czf chatbot_backup.tar.gz KALI-Companion/
```

## 📞 Getting Help

If you encounter issues not covered in this guide:

1. **Check the main README.md** for additional troubleshooting
2. **Run the test script** to identify specific problems
3. **Review Flask application logs** for error details
4. **Verify all prerequisites** are properly installed
5. **Check Kali Linux documentation** for system-specific issues

## 🎯 Next Steps

After successful installation:

1. **Familiarize yourself** with the web interface
2. **Test basic functionality** with simple queries
3. **Explore different Kali tools** through the chatbot
4. **Practice ethical hacking scenarios** in controlled environments
5. **Customize the application** for your specific needs

---

**Happy Hacking! 🔒🐧**

*Remember: Always use these tools responsibly and with proper authorization.*

