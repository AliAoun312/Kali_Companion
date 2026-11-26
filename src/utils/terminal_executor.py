import subprocess
import time
import os
import threading
import tempfile

class SimpleTerminalExecutor:
    def __init__(self):
        self.command_counter = 0
    
    def execute_in_new_terminal(self, command):
        """
        Execute a command in a new, visible terminal window and capture output.
        Tries multiple terminal emulators for maximum compatibility on Kali Linux.
        """
        self.command_counter += 1
        session_name = f"KaliTool_{self.command_counter}"
        
        # Create a temporary file to capture output
        output_file = tempfile.NamedTemporaryFile(mode='w+', delete=False, suffix='.log')
        output_file_path = output_file.name
        output_file.close()
        
        # Enhanced command that shows more information, captures output, and keeps terminal open
        enhanced_command = f"""
echo "=========================================="
echo "Kali Linux Cybersecurity Tool Execution"
echo "=========================================="
echo "Command: {command}"
echo "Session: {session_name}"
echo "Time: $(date)"
echo "Output File: {output_file_path}"
echo "=========================================="
echo ""

# Execute the command and capture output
echo "COMMAND_START: {command}" >> {output_file_path}
echo "TIMESTAMP: $(date)" >> {output_file_path}
echo "SESSION: {session_name}" >> {output_file_path}
echo "OUTPUT_BEGIN" >> {output_file_path}

# Run the actual command and capture both stdout and stderr
({command}) 2>&1 | tee -a {output_file_path}
exit_code=$?

echo "OUTPUT_END" >> {output_file_path}
echo "EXIT_CODE: $exit_code" >> {output_file_path}
echo "COMMAND_END" >> {output_file_path}

echo ""
echo "=========================================="
echo "Command execution completed."
echo "Exit code: $exit_code"
echo "Output saved to: {output_file_path}"
echo "Time: $(date)"
echo "Press Enter to close this terminal..."
read
"""
        
        # Use only Konsole for command execution
        terminal_cmd = f"konsole --title 'Kali Security Tool - {session_name}' -e bash -c '{enhanced_command}'"
        
        try:
            # Check if Konsole is available
            konsole_check = subprocess.run(['which', 'konsole'], capture_output=True, text=True)
            if konsole_check.returncode != 0:
                # Konsole not available, fall back to background execution
                return self.execute_in_background(command, session_name, output_file_path)
            
            # Execute the Konsole command
            process = subprocess.Popen(
                terminal_cmd, 
                shell=True, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.PIPE,
                start_new_session=True  # Detach from parent process
            )
            
            # Give the terminal a moment to start
            time.sleep(0.5)
            
            # Check if the process started successfully
            if process.poll() is None or process.returncode == 0:
                return {
                    'success': True,
                    'message': f'Command executed in new Konsole window',
                    'command': command,
                    'session_name': session_name,
                    'terminal_type': 'konsole',
                    'output_file': output_file_path
                }
            else:
                # Konsole failed to start, fall back to background execution
                return self.execute_in_background(command, session_name, output_file_path)
                
        except Exception as e:
            # If Konsole fails, fall back to background execution
            return self.execute_in_background(command, session_name, output_file_path)
    
    def execute_in_background(self, command, session_name, output_file_path):
        """
        Execute command in background and capture output when no GUI terminal is available.
        """
        try:
            # Prepare the command with output capture
            full_command = f"""
echo "COMMAND_START: {command}" > {output_file_path}
echo "TIMESTAMP: $(date)" >> {output_file_path}
echo "SESSION: {session_name}" >> {output_file_path}
echo "OUTPUT_BEGIN" >> {output_file_path}
({command}) 2>&1 >> {output_file_path}
exit_code=$?
echo "OUTPUT_END" >> {output_file_path}
echo "EXIT_CODE: $exit_code" >> {output_file_path}
echo "COMMAND_END" >> {output_file_path}
"""
            
            process = subprocess.Popen(
                full_command,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            # Wait for command to complete (with timeout)
            try:
                stdout, stderr = process.communicate(timeout=30)
                return {
                    'success': True,
                    'message': 'Command executed in background (no GUI terminal available)',
                    'command': command,
                    'session_name': session_name,
                    'terminal_type': 'background',
                    'output_file': output_file_path,
                    'note': 'Output captured to file and will be saved to chat history'
                }
            except subprocess.TimeoutExpired:
                process.kill()
                return {
                    'success': False,
                    'error': 'Command execution timed out (30 seconds)',
                    'command': command,
                    'session_name': session_name,
                    'output_file': output_file_path
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': f'Failed to execute command: {str(e)}',
                'command': command,
                'session_name': session_name
            }
    
    def read_command_output(self, output_file_path, max_wait_time=10):
        """
        Read the output from a command execution file.
        Waits for the command to complete or timeout.
        """
        start_time = time.time()
        
        while time.time() - start_time < max_wait_time:
            try:
                if os.path.exists(output_file_path):
                    with open(output_file_path, 'r') as f:
                        content = f.read()
                        
                    # Check if command has completed
                    if 'COMMAND_END' in content:
                        return self.parse_command_output(content)
                    
                time.sleep(0.5)  # Wait a bit before checking again
                
            except Exception as e:
                continue
        
        # Timeout - read whatever we have
        try:
            if os.path.exists(output_file_path):
                with open(output_file_path, 'r') as f:
                    content = f.read()
                return self.parse_command_output(content, timeout=True)
        except:
            pass
            
        return {
            'output': 'No output captured (command may still be running)',
            'exit_code': None,
            'timeout': True
        }
    
    def parse_command_output(self, content, timeout=False):
        """
        Parse the captured command output from the log file.
        """
        lines = content.split('\n')
        
        # Extract metadata
        command = None
        timestamp = None
        session = None
        exit_code = None
        
        # Extract output content
        output_lines = []
        in_output = False
        
        for line in lines:
            if line.startswith('COMMAND_START:'):
                command = line.replace('COMMAND_START:', '').strip()
            elif line.startswith('TIMESTAMP:'):
                timestamp = line.replace('TIMESTAMP:', '').strip()
            elif line.startswith('SESSION:'):
                session = line.replace('SESSION:', '').strip()
            elif line.startswith('EXIT_CODE:'):
                exit_code = line.replace('EXIT_CODE:', '').strip()
            elif line == 'OUTPUT_BEGIN':
                in_output = True
            elif line == 'OUTPUT_END':
                in_output = False
            elif in_output:
                output_lines.append(line)
        
        return {
            'command': command,
            'timestamp': timestamp,
            'session': session,
            'output': '\n'.join(output_lines),
            'exit_code': exit_code,
            'timeout': timeout
        }
    
    def get_available_terminals(self):
        """Check if Konsole is available on the system"""
        try:
            result = subprocess.run(['which', 'konsole'], capture_output=True, text=True)
            if result.returncode == 0:
                return {
                    'konsole': {
                        'name': 'Konsole',
                        'path': result.stdout.strip()
                    }
                }
        except:
            pass
        
        return {}

# Global instance
terminal_executor = SimpleTerminalExecutor()

def validate_command(command):
    """
    Validate command for security.
    Returns (is_safe, reason) tuple.
    """
    # List of dangerous commands/patterns
    dangerous_patterns = [
        'rm -rf /',
        'rm -rf *',
        'dd if=',
        'mkfs',
        'format',
        '> /dev/sd',
        '> /dev/hd', 
        'shutdown',
        'reboot',
        'halt',
        'init 0',
        'init 6',
        'systemctl poweroff',
        'systemctl reboot',
        'fdisk',
        'parted',
        'cfdisk',
        ':(){ :|:& };:',  # Fork bomb
        'chmod 777 /',
        'chown root /',
        'passwd root'
    ]
    
    command_lower = command.lower().strip()
    
    for pattern in dangerous_patterns:
        if pattern in command_lower:
            return False, f"Command contains dangerous pattern: {pattern}"
    
    # Check for suspicious redirections
    if any(redirect in command for redirect in ['> /etc/', '> /bin/', '> /usr/', '> /var/']):
        return False, "Command attempts to write to system directories"
    
    # Check for privilege escalation attempts (allow sudo for legitimate use)
    if command_lower.startswith('sudo su') or 'sudo -i' in command_lower:
        return False, "Command attempts privilege escalation"
    
    return True, "Command appears safe"

