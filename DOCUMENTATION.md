#     KALI-Companion


# 🔒 Kali Linux Cybersecurity AI Powered Chatbot 

A streamlined AI-powered cybersecurity assistant designed specifically for Kali Linux users. This version focuses on core functionality: AI-powered cybersecurity guidance with direct terminal execution and automatic chat history logging.

## ✨ Key Features

- **🤖 AI-Powered Cybersecurity Expert**: Uses Google Gemini API with specialized cybersecurity knowledge
- **🖥️ Konsole Terminal Execution**: Commands open exclusively in Konsole windows for consistent experience
- **📝 Automatic Chat History**: All conversations automatically saved to timestamped text files
- **🎨 Formatted Responses**: AI responses are beautifully formatted with markdown support, syntax highlighting, and security keyword emphasis
- **🛠️ Comprehensive Tool Database**: Built-in knowledge of popular Kali Linux security tools
- **🔒 Security-First Design**: Built-in command validation and ethical hacking guidelines
- **⚡ Simplified Architecture**: No user management or complex session tracking - just pure functionality

## 🚀 Quick Start

### Prerequisites

- **Kali Linux** (or any Linux distribution with GUI)
- **Python 3.8+** with pip
- **GUI Terminal Emulator** (Konsole)
- **Google Gemini API Key** (free from Google AI Studio)

### Installation

1. **Extract the application**:
   ```bash
   tar -xzf KALI-Companion.tar.gz
   cd KALI-Companion
   ```

2. **Set up Python environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Configure API key**:
   ```bash
   export GEMINI_API_KEY="your-actual-api-key-here"
   # Or add to ~/.bashrc for persistence
   echo 'export GEMINI_API_KEY="your-api-key"' >> ~/.bashrc
   ```

4. **Run the application**:
   ```bash
   python run_app.py
   ```

5. **Open in browser**:
   Navigate to `http://localhost:5001`

## 🔑 Getting Your Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated key
5. Set it as an environment variable (see installation step 3)

## 💬 How to Use

### Basic Chat
- Ask cybersecurity questions in natural language
- Request tool recommendations for specific tasks
- Get explanations of security concepts and techniques

### Command Execution
1. Ask for a specific security task (e.g., "How do I scan for open ports on 192.168.1.1?")
2. The AI will provide a detailed response with the exact command
3. Click the **"🚀 Execute in New Terminal"** button
4. A new terminal window will open showing the command execution in real-time
5. The terminal stays open so you can see the full output and interact with the command
6. **Command output is automatically captured and saved to chat history**

### Chat History
- All conversations are automatically saved to `chat_history/` directory
- Each session gets its own timestamped text file (e.g., `chat_session_20250730_152440.txt`)
- View previous sessions from the sidebar
- History includes all messages, commands, execution results, and **complete command output**
- No manual saving required - everything is logged automatically
- **Terminal output is captured in real-time and added to chat history**

## 🛠️ Supported Tools

The chatbot has extensive knowledge of Kali Linux tools including:

### Network Scanning
- nmap, masscan, zmap, unicornscan

### Web Testing  
- nikto, dirb, gobuster, sqlmap, burpsuite, owasp-zap

### Wireless Security
- aircrack-ng, reaver, wifite, kismet, airodump-ng

### Exploitation
- metasploit, searchsploit, exploit-db, armitage

### Forensics
- autopsy, volatility, binwalk, foremost, sleuthkit

### Password Attacks
- john, hashcat, hydra, medusa, crunch

### Social Engineering
- setoolkit, maltego, recon-ng

### Reverse Engineering
- radare2, ghidra, strings, objdump, gdb

### Vulnerability Scanning
- openvas, nessus, nikto, w3af

### Information Gathering
- whois, dig, nslookup, theHarvester, maltego

## 🔒 Security Features

### Command Validation
The application includes built-in security measures:
- Blocks dangerous system commands (rm -rf /, shutdown, etc.)
- Prevents privilege escalation attempts
- Validates commands before execution
- Provides warnings for potentially harmful operations

### Ethical Guidelines
- Always reminds users about legal and ethical considerations
- Emphasizes the importance of proper authorization
- Designed for educational and authorized testing purposes only

## 📁 Project Structure

```
KALI-Companion/
├── src/
│   ├── routes/
│   │   └── chatbot.py             # Main API routes
│   ├── utils/
│   │   ├── chat_history.py        # Chat history management
│   │   ├── terminal_executor.py   # Terminal execution logic
│   │   └── language_manager.py    # Messeges translation 
│   ├── static/
│   │   ├── index.html             # Web interface
│   │   └── favicon.ico            # header icon
│   └── translations/
│       ├── ar.json                # Arabic pretranslated phrases
│       ├── de.json                # Deutch pretranslated phrases
│       ├── en.json                # English pretranslated phrases
│       ├── es.json                # Spanish pretranslated phrases
│       └── fr.json                # French pretranslated phrases
├── chat_history/                  # Auto-generated chat logs
├── requirements.txt               # Python dependencies
├── run_app.py                     # Application entry point
└── DOCUMENTATION.md                      # This file
```

## 🔧 Configuration

### Environment Variables
- `GEMINI_API_KEY`: Your Google Gemini API key (required)

### Application Settings
Edit `run_app.py` to modify:
- Server host and port (default: 0.0.0.0:5001)
- Chat history directory location

## 🖥️ Terminal Compatibility

The application uses **Konsole exclusively** for command execution:
- **Konsole**: KDE Konsole terminal emulator (preferred and only supported)
- **Background Fallback**: If Konsole is not available, commands run in background with full output capture
- **Installation**: `sudo apt install konsole` (usually pre-installed on KDE environments)

### Konsole Features:
- **Feature-rich**: Advanced features for power users
- **Integrated**: Seamless integration with KDE Plasma desktop
- **Customizable**: Highly configurable to suit user preferences
- **Reliable**: Stable and well-tested terminal emulator

## 📝 Chat History Format

Chat sessions are saved as human-readable text files with:
- Timestamp for each message
- Clear separation between user, assistant, and system messages
- Command execution logs
- **Complete command output capture**
- Exit codes and execution status
- Error messages and system notifications

Example format:
```
============================================================
[2025-07-30 15:25:16] USER
============================================================
How do I use nmap to scan for open ports?

============================================================
[2025-07-30 15:25:18] ASSISTANT
============================================================
To scan for open ports using nmap, you can use the following command...

COMMAND: nmap -sS -O 192.168.1.1
TOOL: nmap

============================================================
[2025-07-30 15:25:20] SYSTEM
============================================================
EXECUTING COMMAND: nmap -sS -O 192.168.1.1

============================================================
[2025-07-30 15:25:22] SYSTEM
============================================================
COMMAND EXECUTED SUCCESSFULLY: Command executed in new konsole

============================================================
[2025-07-30 15:25:25] SYSTEM
============================================================
COMMAND OUTPUT:
Starting Nmap 7.94 ( https://nmap.org ) at 2025-07-30 15:25 EDT
Nmap scan report for 192.168.1.1
Host is up (0.0012s latency).
Not shown: 998 closed ports
PORT   STATE SERVICE
22/tcp open  ssh
80/tcp open  http

============================================================
[2025-07-30 15:25:25] SYSTEM
============================================================
COMMAND EXIT CODE: 0

============================================================
[2025-07-30 15:25:25] SYSTEM
============================================================
COMMAND COMPLETED
```

## 🚨 Important Security Notes

### Legal Compliance
- **Always obtain proper authorization** before scanning or testing systems
- Only use on systems you own or have explicit permission to test
- Follow responsible disclosure practices for any vulnerabilities found
- Comply with local laws and regulations regarding cybersecurity testing

### Safe Usage
- Test commands in isolated environments first
- Understand what each command does before execution
- Keep systems and tools updated
- Use strong authentication and access controls

## 🔧 Troubleshooting

### Common Issues

**"API key not valid" error**
- Verify your GEMINI_API_KEY is set correctly: `echo $GEMINI_API_KEY`
- Check that the API key is active in Google AI Studio
- Ensure no extra spaces or characters in the key

**"No GUI terminal emulator available"**
- Install a terminal emulator: `sudo apt install konsole`
- Verify you're running in a GUI environment (not SSH without X11)
- Check that DISPLAY variable is set: `echo $DISPLAY`

**Commands not executing visually**
- Ensure you have a GUI desktop environment
- Try installing different terminal emulators
- Check file permissions on the application directory

**Chat history not saving**
- Verify write permissions in the application directory
- Check available disk space: `df -h`
- Ensure the chat_history directory exists and is writable

### Getting Help

If you encounter issues:
1. Check the browser console for JavaScript errors (F12)
2. Look at the Flask application logs in the terminal
3. Verify all prerequisites are installed
4. Test with simple commands first (e.g., "echo hello")

## 🔄 Updates and Maintenance

### Keeping Up to Date
- Regularly update Python dependencies: `pip install -r requirements.txt --upgrade`
- Monitor for new Kali Linux tools and update the tool database
- Keep your Gemini API key secure and rotate periodically

### Backup
- Regularly backup your `chat_history/` directory
- Export important conversations before major updates
- Keep a copy of your configuration settings

## 🆚 Differences from Full Version


## 🤝 Contributing

This is a specialized tool for cybersecurity professionals. Contributions should focus on:
- Adding new Kali Linux tools and techniques
- Improving security validation
- Enhancing the user interface
- Better error handling and logging
- Chat history management improvements

## 📄 License

This project is for educational and authorized security testing purposes only. Users are responsible for ensuring compliance with applicable laws and regulations.



**Remember: With great power comes great responsibility. Use these tools ethically and legally!** 🔒

## 🔍 Example Usage

### Basic Network Scanning
```
User: "How do I scan for open ports on my local network?"
AI: Provides nmap command with explanation
User: Clicks "Execute in New Terminal"
Result: New terminal opens showing live nmap scan results
```

### Web Application Testing
```
User: "I want to test a web application for SQL injection"
AI: Recommends sqlmap with specific parameters
User: Executes command in terminal
Result: Live sqlmap execution with real-time output
```

### Wireless Security Testing
```
User: "How do I capture WiFi handshakes?"
AI: Provides aircrack-ng workflow
User: Executes each step in separate terminals
Result: Multiple terminals showing different aspects of WiFi testing
```

This simplified version provides all the core functionality you need for cybersecurity work without the complexity of user management or session tracking!



## 📊 Output Capture Features

### Automatic Output Logging
- **Real-time Capture**: Command output is captured as it's generated
- **Complete Logs**: Both stdout and stderr are captured
- **Exit Codes**: Command exit status is recorded for debugging
- **Timestamps**: All output includes execution timestamps
- **Background Fallback**: If GUI terminals aren't available, commands run in background with full output capture

### Output Processing
- **Intelligent Parsing**: Output is parsed and formatted for readability
- **Large Output Handling**: Long command outputs are captured completely
- **Error Detection**: Failed commands and error messages are clearly marked
- **Session Tracking**: Each command execution gets a unique session identifier

### Chat History Integration
- **Seamless Integration**: Command output appears in chat history automatically
- **Searchable History**: All output is saved as searchable text
- **Persistent Storage**: Output is preserved across application restarts
- **Export Friendly**: Chat history files can be easily shared or archived

### Technical Details
- **Temporary Files**: Uses secure temporary files for output capture
- **Background Threads**: Non-blocking output processing
- **Cleanup**: Automatic cleanup of temporary files after processing
- **Timeout Handling**: Commands that run too long are handled gracefully
- **Memory Efficient**: Large outputs are streamed rather than loaded entirely into memory

This ensures that every command you execute through the chatbot is fully documented and available for future reference, making it an excellent tool for learning, documentation, and forensic analysis of your cybersecurity activities.


## 🎨 Response Formatting Features

### Enhanced Text Formatting
- **Markdown Support**: Full markdown rendering including headers, bold, italic, and code blocks
- **Syntax Highlighting**: Code snippets and commands are highlighted with appropriate styling
- **Security Keywords**: Important cybersecurity terms are automatically highlighted in red
- **Structured Lists**: Bullet points and numbered lists are properly formatted
- **Code Blocks**: Inline code and command snippets have distinct styling

### Visual Enhancements
- **Header Hierarchy**: H1, H2, H3 headers with appropriate sizing and green coloring
- **Emphasis Styling**: Bold and italic text properly rendered
- **Code Highlighting**: Commands and code snippets with background highlighting
- **Keyword Recognition**: Automatic highlighting of tools like `nmap`, `metasploit`, `burpsuite`, etc.
- **Responsive Layout**: Formatted content adapts to different screen sizes

### Security-Focused Formatting
The response formatter automatically recognizes and highlights cybersecurity-related terms:
- **Tools**: nmap, metasploit, burpsuite, sqlmap, nikto, dirb, gobuster, hydra, john, hashcat, aircrack-ng, wireshark, tcpdump
- **Concepts**: vulnerability, exploit, payload, backdoor, shell, reverse, penetration, reconnaissance, enumeration
- **Techniques**: privilege escalation, buffer overflow, injection, xss, csrf, authentication, authorization

This ensures that important security information stands out and is easily identifiable in the chat interface.

