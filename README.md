# KALI-Companion

# 🔐 Kali Linux Cybersecurity AI Chatbot

An intelligent **AI-powered assistant** designed for ethical hackers, penetration testers, cybersecurity students, and professionals using Kali Linux. This tool acts as your real-time AI guide to Linux-based security operations, offering live terminal execution, structured chat logging, command explanations, and multilingual support — all built around a simple, secure, and extensible architecture.

> 💡 Powered by **Google Gemini API** with deep knowledge of Kali Linux tools and cybersecurity practices.

---

## 🌍 Project Overview

This chatbot empowers users with:
- Instant explanations of security concepts
- Automated execution of common penetration testing tasks
- Markdown-enhanced responses with real-time terminal output
- A safe, offline-friendly interface to interact with Kali tools

Whether you’re learning cybersecurity, doing a red team assessment, or automating tasks, this assistant makes interaction with complex tools more intuitive, traceable, and multilingual.

---

## ✨ Key Features

- 🤖 **Cybersecurity AI Expert**  
  Powered by Gemini API, trained on ethical hacking and Kali tools  
- 🖥️ **Live Terminal Execution**  
  Executes commands in new **Konsole** windows with full output capture  
- 📝 **Auto Chat History**  
  Saves each session as a timestamped log (including terminal outputs)  
- 🌐 **Multilingual Support**  
  Includes built-in translations for Arabic, French, Spanish, German, and English  
- 🎨 **Formatted Responses**  
  Markdown support, syntax highlighting, code emphasis, and security keywords highlighted  
- 🛠️ **Tool-Aware Intelligence**  
  Recognizes tools like `nmap`, `sqlmap`, `hydra`, `aircrack-ng`, and explains their usage  
- 🔒 **Security-First Command Validation**  
  Blocks dangerous or unauthorized commands and enforces ethical usage
- 📦 **Lightweight & Extensible**  
  Minimal architecture — no database, no user auth — perfect for local, private use

---

## 🚀 Quick Start

### ✅ Prerequisites

- **Kali Linux 2023.1+** (or compatible Debian/Ubuntu distro)
- Python 3.8+  
- Konsole terminal emulator (`sudo apt install konsole`)  
- Gemini API Key from [Google AI Studio](https://makersuite.google.com/app/apikey)  

### 🛠️ Installation

```bash
# Extract or clone repository
cd ~/Desktop
tar -xzf KALI-Companion.tar.gz
cd KALI-Companion

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set Gemini API Key
export GEMINI_API_KEY="your-api-key"
echo 'export GEMINI_API_KEY="your-api-key"' >> ~/.bashrc
source ~/.bashrc

# Run the app
python3 run_app.py


```
For more info ==> check [DOCUMENTATION FILE](DOCUMENTATION.md)

