#!/usr/bin/env python3
"""
JARVIS API Server
Provides REST API endpoints for the Electron UI to communicate with the Python backend
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys
from datetime import datetime

# Add parent directory to path to import JARVIS modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# Import JARVIS AI
jarvis_ai = None
# Skip AI module import to avoid compatibility issues
# Running in simple response mode

@app.route('/api/chat', methods=['POST'])
def chat():
    """Process user message and return AI response"""
    try:
        data = request.json
        message = data.get('message', '')
        settings = data.get('settings', {})
        
        if not jarvis_ai:
            # Simple responses without AI backend
            responses = {
                'hello': 'Hello! I am JARVIS, your AI assistant.',
                'time': f'The current time is {datetime.now().strftime("%H:%M:%S")}.',
                'status': 'All systems are operational.',
                'help': 'I can help you with various tasks. Try asking about the weather, time, or status.',
                'weather': 'I apologize, but I cannot provide weather information in this mode.',
                'news': 'I apologize, but I cannot provide news updates in this mode.',
            }
            
            response = responses.get(message.lower(), f'I received your message: "{message}". I am running in simple mode without the full AI backend.')
            
            return jsonify({
                'response': response,
                'status': 'success',
                'ai_available': False
            })
        
        # Process the message
        response = jarvis_ai.process_command(message)
        
        return jsonify({
            'response': response,
            'status': 'success',
            'ai_available': True
        })
    except Exception as e:
        return jsonify({
            'error': str(e),
            'response': f'An error occurred: {str(e)}',
            'status': 'error'
        }), 500

@app.route('/api/status', methods=['GET'])
def status():
    """Get system status"""
    return jsonify({
        'status': 'online',
        'ai_initialized': jarvis_ai is not None,
        'ai_provider': 'Groq' if jarvis_ai and jarvis_ai.groq_client else 'OpenAI' if jarvis_ai and jarvis_ai.openai_client else 'None'
    })

@app.route('/api/voice/speak', methods=['POST'])
def speak():
    """Convert text to speech"""
    try:
        data = request.json
        text = data.get('text', '')
        settings = data.get('settings', {})
        
        # Voice synthesis would be handled here
        # For now, return success
        return jsonify({
            'status': 'success',
            'message': 'Voice synthesis triggered'
        })
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500

@app.route('/api/settings', methods=['POST'])
def update_settings():
    """Update voice settings"""
    try:
        data = request.json
        settings = data.get('settings', {})
        
        # Update settings logic would go here
        return jsonify({
            'status': 'success',
            'settings': settings
        })
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500

if __name__ == '__main__':
    print("Starting JARVIS API Server on port 5000...")
    try:
        app.run(host='0.0.0.0', port=5000, debug=False, threaded=True, use_reloader=False)
    except KeyboardInterrupt:
        print("\nServer stopped by user")
    except Exception as e:
        print(f"Server error: {e}")
