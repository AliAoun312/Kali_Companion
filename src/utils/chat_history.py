import os
import json
from datetime import datetime
from typing import Dict, List, Optional

class ChatHistoryManager:
    def __init__(self, history_dir: str = "chat_history"):
        self.history_dir = history_dir
        os.makedirs(history_dir, exist_ok=True)
        self.current_session_file = os.path.join(history_dir, f"chat_session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
        
    def save_message(self, message_type: str, content: str, command: Optional[str] = None, tool_name: Optional[str] = None):
        """Save a message to the current chat session file"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        with open(self.current_session_file, 'a', encoding='utf-8') as f:
            f.write(f"\n{'='*60}\n")
            f.write(f"[{timestamp}] {message_type.upper()}\n")
            f.write(f"{'='*60}\n")
            f.write(f"{content}\n")
            
            if command:
                f.write(f"\nCOMMAND: {command}\n")
            if tool_name:
                f.write(f"TOOL: {tool_name}\n")
            
            f.write(f"\n")
    
    def save_user_message(self, message: str):
        """Save user message to chat history"""
        self.save_message("USER", message)
    
    def save_bot_response(self, response: str, command: Optional[str] = None, tool_name: Optional[str] = None):
        """Save bot response to chat history"""
        self.save_message("ASSISTANT", response, command, tool_name)
    
    def save_system_message(self, message: str):
        """Save system message to chat history"""
        self.save_message("SYSTEM", message)
    
    def save_command_output(self, command: str, output: str, exit_code: Optional[str] = None):
        """Save command output to chat history with structured format"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        with open(self.current_session_file, 'a', encoding='utf-8') as f:
            f.write(f"\n{'='*60}\n")
            f.write(f"[{timestamp}] COMMAND_OUTPUT\n")
            f.write(f"{'='*60}\n")
            f.write(f"COMMAND: {command}\n")
            if exit_code is not None:
                f.write(f"EXIT_CODE: {exit_code}\n")
            f.write(f"OUTPUT:\n{output}\n")
            f.write(f"\n")
    
    def get_recent_history(self, lines: int = 50) -> str:
        """Get recent chat history"""
        try:
            with open(self.current_session_file, 'r', encoding='utf-8') as f:
                all_lines = f.readlines()
                recent_lines = all_lines[-lines:] if len(all_lines) > lines else all_lines
                return ''.join(recent_lines)
        except FileNotFoundError:
            return "No chat history available."
    
    def list_session_files(self) -> List[str]:
        """List all chat session files"""
        files = []
        for filename in os.listdir(self.history_dir):
            if filename.startswith('chat_session_') and filename.endswith('.txt'):
                files.append(os.path.join(self.history_dir, filename))
        return sorted(files, reverse=True)  # Most recent first
    
    def get_session_summary(self, session_file: str) -> Dict:
        """Get summary information about a chat session"""
        try:
            with open(session_file, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Extract basic info
            lines = content.split('\n')
            message_count = content.count('[') - content.count('COMMAND:') - content.count('TOOL:')
            
            # Get first and last timestamps
            timestamps = []
            for line in lines:
                if line.startswith('[') and ']' in line:
                    try:
                        timestamp_str = line.split(']')[0][1:]
                        timestamps.append(timestamp_str)
                    except:
                        continue
            
            return {
                'file': session_file,
                'filename': os.path.basename(session_file),
                'message_count': message_count,
                'start_time': timestamps[0] if timestamps else 'Unknown',
                'end_time': timestamps[-1] if timestamps else 'Unknown',
                'size': os.path.getsize(session_file)
            }
        except Exception as e:
            return {
                'file': session_file,
                'filename': os.path.basename(session_file),
                'error': str(e)
            }
    
    def get_session_content(self, session_file: str) -> Dict:
        """Get the full content of a specific chat session"""
        try:
            with open(session_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Parse the content into structured messages
            messages = []
            lines = content.split('\n')
            current_message = None
            
            for line in lines:
                # Check for message headers (timestamp + message type)
                # Format: [YYYY-MM-DD HH:MM:SS] MESSAGE_TYPE
                if (line.startswith('[') and ']' in line and line.count('[') == 1 and 
                    len(line.split(']')) == 2 and line.split(']')[1].strip() in ['USER', 'ASSISTANT', 'SYSTEM', 'COMMAND_OUTPUT']):
                    # Save previous message if exists
                    if current_message:
                        messages.append(current_message)
                    
                    # Extract timestamp and message type
                    try:
                        timestamp_end = line.find(']')
                        timestamp = line[1:timestamp_end]
                        message_type = line[timestamp_end + 1:].strip()
                        
                        current_message = {
                            'timestamp': timestamp,
                            'type': message_type,
                            'content': '',
                            'command': None,
                            'tool': None,
                            'exit_code': None,
                            'output': None
                        }
                    except:
                        continue
                        
                elif line.startswith('COMMAND: ') and current_message:
                    if current_message['type'] == 'COMMAND_OUTPUT':
                        current_message['command'] = line[9:]
                    else:
                        current_message['command'] = line[9:]
                elif line.startswith('TOOL: ') and current_message:
                    current_message['tool'] = line[6:]
                elif line.startswith('EXIT_CODE: ') and current_message and current_message['type'] == 'COMMAND_OUTPUT':
                    current_message['exit_code'] = line[11:]
                elif line.startswith('OUTPUT:') and current_message and current_message['type'] == 'COMMAND_OUTPUT':
                    # Start capturing output content
                    current_message['output'] = ''
                    continue
                elif line.startswith('='):
                    # Skip separator lines
                    continue
                elif current_message and line.strip():
                    # Add content to current message
                    if current_message['type'] == 'COMMAND_OUTPUT' and current_message['output'] is not None:
                        # Add to output field for command output messages
                        if current_message['output']:
                            current_message['output'] += '\n' + line
                        else:
                            current_message['output'] = line
                    else:
                        # Add to content field for regular messages
                        if current_message['content']:
                            current_message['content'] += '\n' + line
                        else:
                            current_message['content'] = line
            
            # Add the last message
            if current_message:
                messages.append(current_message)
            
            return {
                'success': True,
                'file': session_file,
                'filename': os.path.basename(session_file),
                'messages': messages,
                'total_messages': len(messages)
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'file': session_file,
                'filename': os.path.basename(session_file)
            }

# Global instance
chat_history = ChatHistoryManager()

