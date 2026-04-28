#!/usr/bin/env python3
"""
Simple JARVIS API Server - Minimal version with Groq API via requests
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import os
import requests
from dotenv import load_dotenv
import wikipedia

app = Flask(__name__)
CORS(app)

# Load environment variables
# Try .env in current directory first, then parent directory
env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')
if not os.path.exists(env_path):
    env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env')
load_dotenv(env_path)

# Get Groq API key
groq_api_key = os.environ.get("GROQ_API_KEY")
if groq_api_key:
    print("Groq API key loaded successfully")
else:
    print("GROQ_API_KEY not found in environment variables - running in simple mode")

# Store conversation history (short-term memory)
conversation_history = []

@app.route('/api/chat', methods=['POST'])
def chat():
    """Process user message and return AI response"""
    global conversation_history
    try:
        data = request.json
        message = data.get('message', '')
        message_lower = message.lower()
        
        print(f"Received message: {message}")
        print(f"Groq API key present: {bool(groq_api_key)}")
        
        # Handle quick commands
        if 'time' in message_lower and 'date' in message_lower:
            return jsonify({
                'response': f'The current time is {datetime.now().strftime("%H:%M:%S")} and the date is {datetime.now().strftime("%Y-%m-%d")}.',
                'status': 'success',
                'ai_available': True
            })
        elif 'time' in message_lower:
            return jsonify({
                'response': f'The current time is {datetime.now().strftime("%H:%M:%S")}.',
                'status': 'success',
                'ai_available': True
            })
        elif 'date' in message_lower:
            return jsonify({
                'response': f'The current date is {datetime.now().strftime("%Y-%m-%d")}.',
                'status': 'success',
                'ai_available': True
            })
        elif 'joke' in message_lower:
            jokes = [
                "Why did the scarecrow win an award? Because he was outstanding in his field!",
                "Why don't scientists trust atoms? Because they make up everything!",
                "What do you call a fake noodle? An impasta!",
                "Why did the bicycle fall over? Because it was two-tired!",
                "What do you call a bear with no teeth? A gummy bear!"
            ]
            import random
            return jsonify({
                'response': random.choice(jokes),
                'status': 'success',
                'ai_available': True
            })
        elif 'hello' in message_lower or 'hi' in message_lower or 'hey' in message_lower:
            hour = datetime.now().hour
            if 5 <= hour < 12:
                greeting = "Good morning"
            elif 12 <= hour < 17:
                greeting = "Good afternoon"
            else:
                greeting = "Good evening"
            return jsonify({
                'response': f'{greeting}! I am JARVIS, your AI assistant. How can I help you today?',
                'status': 'success',
                'ai_available': True
            })
        elif 'who is' in message_lower or 'tell me about' in message_lower or 'what is' in message_lower:
            # Wikipedia search
            try:
                # Extract the search term
                search_terms = message_lower.replace('who is', '').replace('tell me about', '').replace('what is', '').strip()
                if search_terms:
                    wikipedia.set_lang("en")
                    result = wikipedia.summary(search_terms, sentences=2)
                    return jsonify({
                        'response': result,
                        'status': 'success',
                        'ai_available': True
                    })
                else:
                    return jsonify({
                        'response': 'Please specify what you want to know about.',
                        'status': 'success',
                        'ai_available': True
                    })
            except wikipedia.exceptions.DisambiguationError as e:
                return jsonify({
                    'response': f'There are multiple results for that. Please be more specific.',
                    'status': 'success',
                    'ai_available': True
                })
            except wikipedia.exceptions.PageError:
                return jsonify({
                    'response': 'I could not find information about that.',
                    'status': 'success',
                    'ai_available': True
                })
            except Exception as e:
                print(f"Wikipedia error: {e}")
                # Fall through to Groq API
        elif 'search for' in message_lower or 'google' in message_lower:
            # Google search
            try:
                search_terms = message_lower.replace('search for', '').replace('google', '').strip()
                if search_terms:
                    search_url = f"https://www.google.com/search?q={search_terms.replace(' ', '+')}"
                    return jsonify({
                        'response': f'Opening Google search for: {search_terms}. You can visit: {search_url}',
                        'url': search_url,
                        'status': 'success',
                        'ai_available': True
                    })
                else:
                    return jsonify({
                        'response': 'Please specify what you want to search for.',
                        'status': 'success',
                        'ai_available': True
                    })
            except Exception as e:
                print(f"Search error: {e}")
                # Fall through to Groq API
        elif 'open' in message_lower and 'website' in message_lower:
            # Open website
            try:
                url = message_lower.replace('open', '').replace('website', '').strip()
                if not url.startswith('http'):
                    url = 'https://' + url
                return jsonify({
                    'response': f'Opening website: {url}',
                    'url': url,
                    'status': 'success',
                    'ai_available': True
                })
            except Exception as e:
                print(f"Open website error: {e}")
                # Fall through to Groq API
        elif 'play' in message_lower and ('music' in message_lower or 'song' in message_lower):
            # Play music via YouTube search
            try:
                song_name = message_lower.replace('play', '').replace('music', '').replace('song', '').strip()
                if song_name:
                    youtube_url = f"https://www.youtube.com/results?search_query={song_name.replace(' ', '+')}"
                    return jsonify({
                        'response': f'Searching for music: {song_name}. You can visit: {youtube_url}',
                        'url': youtube_url,
                        'status': 'success',
                        'ai_available': True
                    })
                else:
                    return jsonify({
                        'response': 'Please specify what music you want to play.',
                        'status': 'success',
                        'ai_available': True
                    })
            except Exception as e:
                print(f"Play music error: {e}")
                # Fall through to Groq API
        elif 'note' in message_lower or 'remember' in message_lower:
            # Take note
            try:
                note_content = message_lower.replace('note', '').replace('remember', '').replace('take a', '').replace('take', '').strip()
                if note_content:
                    return jsonify({
                        'response': f'Note saved: {note_content}',
                        'note': note_content,
                        'status': 'success',
                        'ai_available': True
                    })
                else:
                    return jsonify({
                        'response': 'Please specify what you want me to note.',
                        'status': 'success',
                        'ai_available': True
                    })
            except Exception as e:
                print(f"Take note error: {e}")
                # Fall through to Groq API
        
        # Force use of Groq AI via requests
        if not groq_api_key:
            # Fallback response when no API key
            return jsonify({
                'response': 'I apologize, but I need an API key to answer general questions. Please configure GROQ_API_KEY in the .env file. I can still help with time, date, jokes, Wikipedia searches, and other quick commands.',
                'status': 'success',
                'ai_available': False
            })
        
        # Add user message to conversation history
        conversation_history.append({"role": "user", "content": message})
        
        # Keep only last 10 messages for short-term memory
        if len(conversation_history) > 10:
            conversation_history = conversation_history[-10:]
        
        # Try to use Groq AI via requests
        if groq_api_key:
            try:
                response = requests.post(
                    "https://api.groq.com/openai/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {groq_api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "messages": [
                            {"role": "system", "content": "You are JARVIS, a helpful AI assistant. Be concise and helpful."},
                            {"role": "user", "content": message}
                        ],
                        "model": "llama-3.1-8b-instant",
                        "max_tokens": 1024
                    },
                    timeout=30
                )
                
                if response.status_code == 200:
                    ai_response = response.json()['choices'][0]['message']['content']
                    conversation_history.append({"role": "assistant", "content": ai_response})
                    return jsonify({
                        'response': ai_response,
                        'status': 'success',
                        'ai_available': True
                    })
                else:
                    print(f"Groq API error: {response.status_code} - {response.text}")
                    return jsonify({
                        'error': 'Groq API error',
                        'response': 'Sorry, I encountered an error processing your request.',
                        'status': 'error'
                    }), 500
            except Exception as e:
                print(f"Groq API error: {e}")
                return jsonify({
                    'error': str(e),
                    'response': 'Sorry, I encountered an error processing your request.',
                    'status': 'error'
                }), 500
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'response': f'An error occurred: {str(e)}',
            'status': 'error'
        }), 500

@app.route('/api/clear', methods=['POST'])
def clear_history():
    """Clear conversation history"""
    global conversation_history
    conversation_history = []
    return jsonify({'status': 'success', 'message': 'Conversation history cleared'})

@app.route('/api/status', methods=['GET'])
def status():
    """Get system status"""
    return jsonify({
        'status': 'online',
        'ai_initialized': groq_api_key is not None,
        'ai_provider': 'Groq (via requests)' if groq_api_key else 'None'
    })

if __name__ == '__main__':
    print("Starting JARVIS API Server on port 5000...")
    app.run(host='0.0.0.0', port=5000, debug=False)
