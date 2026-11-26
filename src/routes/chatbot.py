from flask import Blueprint, request, jsonify
import google.generativeai as genai
import os
import json
from src.utils.terminal_executor import terminal_executor, validate_command
from src.utils.chat_history import chat_history
from src.utils.language_manager import language_manager

chatbot_bp = Blueprint('chatbot', __name__)

# Configure Gemini API
# Note: In production, set this as an environment variable
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY','your-api-key-here')
genai.configure(api_key=GEMINI_API_KEY)

# Initialize the model
model = genai.GenerativeModel('gemini-2.0-flash')

# Add new route for language support
@chatbot_bp.route('/languages', methods=['GET'])
def get_supported_languages():
    """Get list of supported languages"""
    try:
        languages = language_manager.get_supported_languages()
        return jsonify({'languages': languages})
    except Exception as e:
        return jsonify({'error': f'Failed to get languages: {str(e)}'}), 500

@chatbot_bp.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        user_language = data.get('language', 'en')  # Default to English
        
        if not user_message:
            error_msg = language_manager.get_text('errors.message_required', user_language)
            return jsonify({'error': error_msg}), 400
        
        # Check if API key is properly configured
        if GEMINI_API_KEY == 'your-api-key-here' or not GEMINI_API_KEY:
            error_msg = "GEMINI_API_KEY is not configured. Please set your Google Gemini API key as an environment variable."
            return jsonify({
                'error': error_msg,
                'response': "❌ **API Configuration Required**\n\nTo use this chatbot, you need to:\n\n1. Get a Google Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)\n2. Set it as an environment variable:\n   ```bash\n   export GEMINI_API_KEY='your-actual-api-key-here'\n   ```\n3. Restart the application\n\n**Note:** This is a security feature to prevent unauthorized API usage.",
                'warning': "Please configure your API key to use the chatbot functionality."
            }), 400
        
        # Auto-detect language if not specified or if specified as 'auto'
        if user_language == 'auto' or not user_language:
            detected_language = language_manager.detect_language_from_text(user_message)
            user_language = detected_language
        
        # Save user message to chat history with language info
        chat_history.save_user_message(f"[{user_language.upper()}] {user_message}")
        
        # Get cybersecurity persona in the user's language
        cybersecurity_persona = language_manager.get_cybersecurity_persona(user_language)
        
        # Construct the full prompt
        full_prompt = f"{cybersecurity_persona}\n\nUser question: {user_message}"
        
        # Generate response using Gemini
        response = model.generate_content(full_prompt)
        
        # Try to parse as JSON, fallback to plain text if needed
        try:
            # Extract JSON from response if it's wrapped in markdown
            response_text = response.text
            if '```json' in response_text:
                json_start = response_text.find('```json') + 7
                json_end = response_text.find('```', json_start)
                json_text = response_text[json_start:json_end].strip()
            elif response_text.strip().startswith('{'):
                json_text = response_text.strip()
            else:
                # Fallback: create JSON structure
                default_warning = language_manager.get_text('ui_warning_message', user_language)
                json_text = json.dumps({
                    "response": response_text,
                    "command": None,
                    "tool_name": None,
                    "warning": default_warning
                })
            
            parsed_response = json.loads(json_text)
        except (json.JSONDecodeError, AttributeError):
            # Fallback response structure
            default_warning = language_manager.get_text('ui_warning_message', user_language)
            parsed_response = {
                "response": response.text if hasattr(response, 'text') else str(response),
                "command": None,
                "tool_name": None,
                "warning": default_warning,
                "language": user_language
            }
        
        # Save bot response to chat history
        chat_history.save_bot_response(
            parsed_response.get('response', ''),
            parsed_response.get('command'),
            parsed_response.get('tool_name')
        )
        
        # Add language info to response
        parsed_response['language'] = user_language
        return jsonify(parsed_response)
        
    except Exception as e:
        user_language = data.get('language', 'en') if 'data' in locals() else 'en'
        error_msg = language_manager.get_text('errors.failed_to_generate', user_language, error=str(e))
        chat_history.save_system_message(f"ERROR: {error_msg}")
        return jsonify({'error': error_msg}), 500

@chatbot_bp.route('/execute', methods=['POST'])
def execute_command():
    try:
        data = request.get_json()
        command = data.get('command', '')
        user_language = data.get('language', 'en')
        
        if not command:
            error_msg = language_manager.get_text('errors.command_required', user_language)
            return jsonify({'error': error_msg}), 400
        
        # Validate command for security
        is_safe, reason = validate_command(command)
        if not is_safe:
            error_msg = language_manager.get_text('errors.command_not_allowed', user_language, reason=reason)
            blocked_msg = language_manager.get_text('system_messages.blocked_command', user_language, command=command, reason=reason)
            chat_history.save_system_message(blocked_msg)
            return jsonify({'error': error_msg}), 403
        
        # Save command execution attempt to chat history
        executing_msg = language_manager.get_text('system_messages.executing_command', user_language, command=command)
        chat_history.save_system_message(executing_msg)
        
        # Execute command using simplified terminal executor
        result = terminal_executor.execute_in_new_terminal(command)
        
        # Save execution result to chat history
        if result.get('success'):
            success_msg = language_manager.get_text('system_messages.command_executed', user_language, message=result.get('message', ''))
            chat_history.save_system_message(success_msg)
            
            # If we have an output file, try to read the command output
            if 'output_file' in result:
                output_file_path = result['output_file']
                
                # Start a background thread to read output and save to chat history
                import threading
                def read_and_save_output():
                    try:
                        # Wait a bit for the command to start producing output
                        import time
                        time.sleep(2)
                        
                        # Read the command output
                        output_data = terminal_executor.read_command_output(output_file_path, max_wait_time=15)
                        
                        if output_data and output_data.get('output'):
                            # Save the command output using structured format
                            output_text = output_data['output'].strip()
                            if output_text:
                                chat_history.save_command_output(
                                    command=output_data.get('command', command),
                                    output=output_text,
                                    exit_code=output_data.get('exit_code')
                                )
                            
                            # Save completion status
                            if output_data.get('timeout'):
                                partial_msg = language_manager.get_text('system_messages.command_partial', user_language)
                                chat_history.save_system_message(partial_msg)
                            else:
                                completed_msg = language_manager.get_text('system_messages.command_completed', user_language)
                                chat_history.save_system_message(completed_msg)
                        else:
                            no_output_msg = language_manager.get_text('system_messages.command_no_output', user_language)
                            chat_history.save_system_message(no_output_msg)
                            
                        # Clean up the temporary output file
                        try:
                            import os
                            if os.path.exists(output_file_path):
                                os.unlink(output_file_path)
                        except:
                            pass
                            
                    except Exception as e:
                        error_reading_msg = language_manager.get_text('system_messages.error_reading_output', user_language, error=str(e))
                        chat_history.save_system_message(error_reading_msg)
                
                # Start the background thread
                output_thread = threading.Thread(target=read_and_save_output, daemon=True)
                output_thread.start()
                
        else:
            failed_msg = language_manager.get_text('system_messages.command_failed', user_language, error=result.get('error', ''))
            chat_history.save_system_message(failed_msg)
        
        return jsonify(result)
        
    except Exception as e:
        user_language = data.get('language', 'en') if 'data' in locals() else 'en'
        error_msg = language_manager.get_text('errors.failed_to_execute', user_language, error=str(e))
        execution_error_msg = language_manager.get_text('system_messages.execution_error', user_language, error=error_msg)
        chat_history.save_system_message(execution_error_msg)
        return jsonify({'error': error_msg}), 500

@chatbot_bp.route('/history', methods=['GET'])
def get_chat_history():
    """Get recent chat history"""
    try:
        lines = request.args.get('lines', 50, type=int)
        language = request.args.get('language', 'en')
        history = chat_history.get_recent_history(lines)
        return jsonify({'history': history})
    except Exception as e:
        language = request.args.get('language', 'en')
        error_msg = language_manager.get_text('errors.failed_to_get_history', language, error=str(e))
        return jsonify({'error': error_msg}), 500

@chatbot_bp.route('/history/sessions', methods=['GET'])
def list_chat_sessions():
    """List all chat session files"""
    try:
        language = request.args.get('language', 'en')
        sessions = []
        session_files = chat_history.list_session_files()
        
        for session_file in session_files[:10]:  # Limit to last 10 sessions
            summary = chat_history.get_session_summary(session_file)
            sessions.append(summary)
        
        return jsonify({'sessions': sessions})
    except Exception as e:
        language = request.args.get('language', 'en')
        error_msg = language_manager.get_text('errors.failed_to_list_sessions', language, error=str(e))
        return jsonify({'error': error_msg}), 500

@chatbot_bp.route('/history/session/<path:filename>', methods=['GET'])
def get_chat_session_content(filename):
    """Get the full content of a specific chat session"""
    try:
        language = request.args.get('language', 'en')
        
        # Construct the full path to the session file
        session_file = os.path.join(chat_history.history_dir, filename)
        
        # Security check: ensure the file is within the history directory
        if not os.path.abspath(session_file).startswith(os.path.abspath(chat_history.history_dir)):
            error_msg = language_manager.get_text('errors.invalid_session_file', language)
            return jsonify({'error': error_msg}), 400
        
        # Check if file exists
        if not os.path.exists(session_file):
            error_msg = language_manager.get_text('errors.session_not_found', language)
            return jsonify({'error': error_msg}), 404
        
        # Get session content
        session_data = chat_history.get_session_content(session_file)
        
        if session_data['success']:
            return jsonify(session_data)
        else:
            error_msg = language_manager.get_text('errors.failed_to_read_session', language, error=session_data['error'])
            return jsonify({'error': error_msg}), 500
            
    except Exception as e:
        language = request.args.get('language', 'en')
        error_msg = language_manager.get_text('errors.failed_to_get_session', language, error=str(e))
        return jsonify({'error': error_msg}), 500

@chatbot_bp.route('/terminals', methods=['GET'])
def get_available_terminals():
    """Get list of available terminal emulators"""
    try:
        language = request.args.get('language', 'en')
        terminals = terminal_executor.get_available_terminals()
        return jsonify({'terminals': terminals})
    except Exception as e:
        language = request.args.get('language', 'en')
        error_msg = language_manager.get_text('errors.failed_to_get_terminals', language, error=str(e))
        return jsonify({'error': error_msg}), 500

@chatbot_bp.route('/tools', methods=['GET'])
def get_kali_tools():
    """Return a list of common Kali Linux tools for reference"""
    language = request.args.get('language', 'en')
    
    tools = {
        "network_scanning": ["nmap", "masscan", "zmap", "unicornscan"],
        "web_testing": ["nikto", "dirb", "gobuster", "sqlmap", "burpsuite", "owasp-zap"],
        "wireless": ["aircrack-ng", "reaver", "wifite", "kismet", "airodump-ng"],
        "exploitation": ["metasploit", "searchsploit", "exploit-db", "armitage"],
        "forensics": ["autopsy", "volatility", "binwalk", "foremost", "sleuthkit"],
        "password_attacks": ["john", "hashcat", "hydra", "medusa", "crunch"],
        "social_engineering": ["setoolkit", "maltego", "recon-ng"],
        "reverse_engineering": ["radare2", "ghidra", "strings", "objdump", "gdb"],
        "vulnerability_scanning": ["openvas", "nessus", "nikto", "w3af"],
        "information_gathering": ["whois", "dig", "nslookup", "theHarvester", "maltego"]
    }
    
    # Get translated category names
    tool_categories = language_manager.load_translations(language).get('tool_categories', {})
    translated_tools = {}
    
    for category, tools_list in tools.items():
        translated_category = tool_categories.get(category, category.replace('_', ' ').upper())
        translated_tools[translated_category] = tools_list
    
    return jsonify(translated_tools)

