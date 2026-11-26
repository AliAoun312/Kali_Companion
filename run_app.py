#!/usr/bin/env python3
import os
import sys

# Add the project root to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from flask import Flask, send_from_directory
from src.routes.chatbot import chatbot_bp

app = Flask(__name__, static_folder=os.path.join(project_root, 'src', 'static'))
app.config['SECRET_KEY'] = 'asdf#FGSgvasgf$5$WGT'

app.register_blueprint(chatbot_bp, url_prefix='/api')

# Create chat history directory if it doesn't exist
chat_history_dir = os.path.join(project_root, 'chat_history')
os.makedirs(chat_history_dir, exist_ok=True)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    static_folder_path = app.static_folder
    if static_folder_path is None:
        return "Static folder not configured", 404

    if path != "" and os.path.exists(os.path.join(static_folder_path, path)):
        return send_from_directory(static_folder_path, path)
    else:
        index_path = os.path.join(static_folder_path, 'index.html')
        if os.path.exists(index_path):
            return send_from_directory(static_folder_path, 'index.html')
        else:
            return "index.html not found", 404

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Run the Cybersecurity Chatbot Flask app.')
    parser.add_argument('--port', type=int, default=5001, help='Port to run the Flask app on.')
    args = parser.parse_args()
    print(f"Starting Cybersecurity Chatbot on http://0.0.0.0:{args.port}")
    app.run(host='0.0.0.0', port=args.port, debug=False)
