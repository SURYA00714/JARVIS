# JARVIS AI Assistant - Comprehensive Project Report

## Project Overview

**Project Name:** JARVIS AI Assistant (JARVIS 1)  
**Version:** 1.0.0  
**Type:** Web-based AI Assistant with Voice Synthesis  
**Architecture:** React Frontend + Flask Python Backend  
**Last Updated:** April 14, 2026

---

## Table of Contents

1. [Project Summary](#project-summary)
2. [Features Implemented](#features-implemented)
3. [Tech Stack & Dependencies](#tech-stack--dependencies)
4. [Project Structure](#project-structure)
5. [Coding Schemes & Patterns](#coding-schemes--patterns)
6. [API Endpoints](#api-endpoints)
7. [Voice Settings Implementation](#voice-settings-implementation)
8. [GitHub Repo Features Integration](#github-repo-features-integration)
9. [Installation & Setup](#installation--setup)
10. [Usage Guide](#usage-guide)
11. [Troubleshooting](#troubleshooting)
12. [Future Enhancements](#future-enhancements)

---

## Project Summary

JARVIS 1 is a modern web-based AI assistant that combines a React frontend with a Python Flask backend. It features voice synthesis, chat capabilities, 3D particle visualization, whiteboard integration, and multiple AI provider support (Groq, OpenAI, Anthropic, Google Gemini). The project draws inspiration from the GitHub repository [kishanrajput23/Jarvis-Desktop-Voice-Assistant](https://github.com/kishanrajput23/Jarvis-Desktop-Voice-Assistant) and implements web-compatible features from that project.

---

## Features Implemented

### Core Features
- ✅ **Chat Interface** - Real-time AI conversation with message history
- ✅ **Voice Synthesis** - Text-to-speech using Web Speech API
- ✅ **Voice Settings** - Dynamic voice selection from browser voices with speed/volume controls
- ✅ **Quick Voice Selection** - Male/Female voice quick-select buttons
- ✅ **3D Particle Sphere** - Three.js visualization that reacts to speaking/listening/processing states
- ✅ **Whiteboard** - Drawing canvas for visual notes and diagrams
- ✅ **Mini Whiteboard** - Inline whiteboard for quick sketches
- ✅ **Quick Commands** - Predefined commands for common actions
- ✅ **Chat History** - Conversation memory with clear functionality
- ✅ **Responsive Design** - Material Design 3 with Tailwind CSS

### AI Features (from GitHub Repo Integration)
- ✅ **Time & Date** - Ask "what time is it" or "what's the date"
- ✅ **Greeting** - Context-aware greetings based on time of day
- ✅ **Jokes** - Random jokes on request
- ✅ **Wikipedia Search** - "who is [person]" or "tell me about [topic]"
- ✅ **Google Search** - "search for [topic]" with URL generation
- ✅ **Open Website** - "open website [URL]" with auto-https prefix
- ✅ **Play Music** - "play music [song name]" opens YouTube search
- ✅ **Take Notes** - "note: [content]" saves notes

### Desktop-Specific Features (Not Implemented)
- ❌ Launch applications (web security restriction)
- ❌ Take screenshots (web security restriction)

---

## Tech Stack & Dependencies

### Frontend (React)
```json
{
  "react": "^18.2.0",
  "react-dom": "^18.2.0",
  "framer-motion": "^10.16.16",
  "three": "^0.160.0"
}
```

### Build Tools
```json
{
  "vite": "^5.0.8",
  "@vitejs/plugin-react": "^4.2.1",
  "tailwindcss": "^3.4.0",
  "autoprefixer": "^10.4.16",
  "postcss": "^8.4.32",
  "electron": "^27.0.0"
}
```

### Backend (Python)
```
flask==3.0.0
flask-cors==4.0.0
python-dotenv==1.0.0
requests==2.31.0
groq==0.4.1
openai==1.6.1
anthropic==0.18.1
google-generativeai==0.3.2
wikipedia==1.4.0
```

### AI Providers
- **Groq** (Primary) - Fast LLM via Groq API
- **OpenAI** - GPT models support
- **Anthropic** - Claude models support
- **Google Gemini** - Google's AI models

---

## Project Structure

```
JARVIS 1/
├── api_server_simple.py          # Main Flask API server
├── api_server.py                  # Alternative API server
├── requirements.txt              # Python dependencies
├── package.json                  # Node.js dependencies
├── vite.config.js               # Vite configuration
├── tailwind.config.js           # Tailwind CSS configuration
├── index.html                   # Entry HTML
├── main.js                      # Electron main process
├── start.bat                    # Windows startup script
├── src/
│   ├── main.jsx                 # React entry point
│   ├── index.css                # Global styles
│   ├── App.jsx                  # Main application component
│   ├── components/
│   │   ├── 3d/
│   │   │   └── ParticleSphere.jsx  # Three.js particle visualization
│   │   └── ui/
│   │       ├── ChatInterface.jsx    # Chat UI component
│   │       ├── Header.jsx           # Header with controls
│   │       ├── SettingsPanel.jsx    # Voice settings modal
│   │       ├── Whiteboard.jsx       # Full whiteboard modal
│   │       ├── MiniWhiteboard.jsx   # Inline whiteboard
│   │       └── QuickCommands.jsx    # Quick command buttons
│   ├── hooks/                   # Custom React hooks
│   └── utils/                   # Utility functions
├── public/                      # Static assets
├── ai/                          # AI-related files
└── node_modules/               # Node.js dependencies
```

---

## Coding Schemes & Patterns

### 1. Component Architecture
- **Functional Components** - All components are functional React components
- **Hooks** - useState, useEffect, useRef for state management
- **Props** - Explicit prop passing for component communication
- **Conditional Rendering** - AnimatePresence for smooth transitions

### 2. State Management
```javascript
// Local component state
const [isSpeaking, setIsSpeaking] = useState(false);

// Refs for DOM manipulation
const messagesEndRef = useRef(null);

// Context for global state (if needed)
```

### 3. API Integration
```javascript
// Fetch pattern
const response = await fetch('http://localhost:5000/api/chat', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ message })
});
```

### 4. Voice Synthesis Pattern
```javascript
// Web Speech API pattern
if ('speechSynthesis' in window) {
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.rate = settings.speed / 150;
  utterance.volume = settings.volume;
  utterance.voice = selectedVoice;
  window.speechSynthesis.speak(utterance);
}
```

### 5. Styling Scheme
- **Tailwind CSS** - Utility-first CSS framework
- **Material Design 3** - Color system and design tokens
- **Framer Motion** - Animation library for smooth transitions
- **Custom CSS Variables** - For dynamic theming

### 6. Error Handling
```javascript
try {
  // API call
  const response = await fetch(...);
  if (!response.ok) throw new Error('API error');
} catch (error) {
  console.error('Error:', error);
  // Fallback behavior
}
```

### 7. Naming Conventions
- **Components** - PascalCase (e.g., ChatInterface)
- **Functions** - camelCase (e.g., handleSendMessage)
- **Constants** - UPPER_SNAKE_CASE
- **Files** - kebab-case or PascalCase for components

---

## API Endpoints

### POST /api/chat
**Description:** Process user message and return AI response

**Request:**
```json
{
  "message": "Hello JARVIS"
}
```

**Response:**
```json
{
  "response": "Hello! I am JARVIS, your AI assistant.",
  "status": "success",
  "ai_available": true
}
```

**Features:**
- Time/Date queries
- Greeting responses
- Joke generation
- Wikipedia search
- Google search
- Website opening
- Music search (YouTube)
- Note taking
- AI conversation via Groq API

### POST /api/clear
**Description:** Clear conversation history

**Response:**
```json
{
  "status": "success",
  "message": "Conversation history cleared"
}
```

### GET /api/status
**Description:** Get system status

**Response:**
```json
{
  "status": "online",
  "ai_initialized": true,
  "ai_provider": "Groq (via requests)"
}
```

---

## Voice Settings Implementation

### Voice Loading
```javascript
useEffect(() => {
  if ('speechSynthesis' in window) {
    const loadVoices = () => {
      const voices = window.speechSynthesis.getVoices();
      setAvailableVoices(voices);
      
      // Set female voice as default
      if (voices.length > 0 && settings.voice === 'default') {
        const femaleVoice = voices.find(v => 
          v.name.toLowerCase().includes('female') || 
          v.name.toLowerCase().includes('woman') ||
          v.name.toLowerCase().includes('zira') ||
          v.name.toLowerCase().includes('samantha')
        );
        if (femaleVoice) {
          setSettings(prev => ({ ...prev, voice: femaleVoice.name }));
        }
      }
    };
    
    loadVoices();
    window.speechSynthesis.onvoiceschanged = loadVoices;
  }
}, []);
```

### Voice Application
```javascript
const getVoiceByName = (voiceName) => {
  if (!availableVoices || availableVoices.length === 0) return null;
  return availableVoices.find(v => v.name === voiceName);
};

// In speech synthesis
const selectedVoice = getVoiceByName(settings.voice);
if (selectedVoice) {
  utterance.voice = selectedVoice;
}
```

### Settings Panel Features
- Dynamic voice dropdown with all browser voices
- Quick select buttons for Male/Female voices
- Speed slider (50-300)
- Volume slider (0-100%)
- Apply button for changes
- Cancel button to discard changes
- Immediate application for quick select buttons

---

## GitHub Repo Features Integration

### Implemented Features

#### 1. Greeting Feature
**Trigger:** "hello", "hi", "hey"  
**Implementation:** Time-aware greeting (morning/afternoon/evening)

#### 2. Time & Date
**Trigger:** "what time is it", "what's the date", "time and date"  
**Implementation:** Python datetime module

#### 3. Jokes
**Trigger:** "tell me a joke"  
**Implementation:** Random joke selection from predefined list

#### 4. Wikipedia Search
**Trigger:** "who is [person]", "tell me about [topic]", "what is [topic]"  
**Implementation:** Python wikipedia library with error handling

#### 5. Google Search
**Trigger:** "search for [topic]", "google [topic]"  
**Implementation:** URL generation for Google search

#### 6. Open Website
**Trigger:** "open website [URL]"  
**Implementation:** URL validation and auto-https prefix

#### 7. Play Music
**Trigger:** "play music [song name]", "play song [song name]"  
**Implementation:** YouTube search URL generation

#### 8. Take Notes
**Trigger:** "note: [content]", "remember [content]"  
**Implementation:** Note content extraction and storage

### Implementation Pattern
```python
# Quick command detection
message_lower = message.lower()

if 'time' in message_lower and 'date' in message_lower:
    return jsonify({
        'response': f'The current time is {datetime.now().strftime("%H:%M:%S")} and the date is {datetime.now().strftime("%Y-%m-%d")}.',
        'status': 'success',
        'ai_available': True
    })
elif 'joke' in message_lower:
    jokes = [...]
    return jsonify({
        'response': random.choice(jokes),
        'status': 'success',
        'ai_available': True
    })
# ... other commands
```

---

## Installation & Setup

### Prerequisites
- Node.js 18+ 
- Python 3.8+
- npm or yarn

### Frontend Setup
```bash
cd "d:\jarvis\Project_Jarvis\JARVIS 1"
npm install
```

### Backend Setup
```bash
cd "d:\jarvis\Project_Jarvis\JARVIS 1"
pip install -r requirements.txt
pip install wikipedia
```

### Environment Variables
Create a `.env` file in the project root:
```
GROQ_API_KEY=your_groq_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
```

### Running the Application

**Start API Server:**
```bash
python api_server_simple.py
```

**Start Frontend:**
```bash
npm run dev
```

**Or use the batch file (Windows):**
```bash
start.bat
```

### Access Points
- Frontend: http://localhost:5173
- API Server: http://localhost:5000

---

## Usage Guide

### Basic Chat
1. Type a message in the chat input
2. Press Enter or click Send
3. JARVIS will respond with voice synthesis

### Voice Settings
1. Click "Voice Settings" button in header
2. Select a voice from dropdown or use quick select buttons
3. Adjust speed and volume sliders
4. Click "Apply" to save changes

### Testing Voice
1. Click "Test Voice" button in header
2. JARVIS will speak a test message with current settings

### Quick Commands
1. Click any quick command button
2. Command is sent to JARVIS automatically

### Whiteboard
1. Click "Whiteboard" button in header
2. Draw on the canvas
3. Clear or save your drawing

### Special Commands
- **"what time is it"** - Get current time
- **"hello"** - Get time-aware greeting
- **"tell me a joke"** - Get a random joke
- **"who is Elon Musk"** - Wikipedia search
- **"search for Python"** - Google search
- **"open website youtube.com"** - Open website
- **"play music Bohemian Rhapsody"** - Search music on YouTube
- **"note: buy groceries"** - Save a note

---

## Troubleshooting

### Voice Not Working
- Check browser compatibility (Chrome, Edge, Safari recommended)
- Ensure Web Speech API is supported
- Try refreshing the browser
- Check voice settings are applied

### API Server Not Responding
- Ensure Python server is running on port 5000
- Check firewall settings
- Verify GROQ_API_KEY is set in .env file
- Check console for error messages

### Voice Selection Issues
- Ensure voices are loaded (check browser voice settings)
- Try selecting a different voice
- Restart the browser
- Clear browser cache

### Black Screen Issue
- Refresh browser (Ctrl+F5)
- Check for JavaScript errors in console
- Ensure all dependencies are installed
- Restart both frontend and backend

### Wikipedia Search Not Working
- Ensure wikipedia package is installed: `pip install wikipedia`
- Check internet connection
- Verify search terms are valid

---

## Development History

### Session 1: Initial Setup
- Created project structure
- Set up React + Vite
- Configured Tailwind CSS
- Set up Flask backend

### Session 2: Core Features
- Implemented chat interface
- Added voice synthesis
- Created particle sphere visualization
- Added whiteboard integration

### Session 3: Voice Settings
- Implemented voice selection modal
- Added dynamic voice loading
- Added speed/volume controls
- Fixed voice application issues

### Session 4: GitHub Features Integration
- Added time/date feature
- Added greeting feature
- Added jokes feature
- Added Wikipedia search
- Added Google search
- Added website opening
- Added music search
- Added note taking

### Session 5: UI Refinements
- Simplified header UI
- Reorganized layout
- Fixed voice selection bugs
- Improved error handling

---

## Known Issues

1. **Voice Selection Only Works Once** - Fixed by improving voice matching logic
2. **Black Screen on Load** - Fixed by reverting voice index changes
3. **Voice Settings Not Opening** - Fixed by adding proper modal rendering
4. **ParticleSphere Syntax Errors** - Occurred during development, resolved

---

## Future Enhancements

### Potential Additions
- Speech recognition (voice input)
- More AI provider integrations
- Enhanced note-taking with file download
- Music playback integration
- Calendar integration
- Weather information
- News updates
- File upload/processing
- Multi-language support
- User authentication
- Cloud sync for chat history

### Desktop Features (Requires Python Desktop App)
- Application launching
- Screenshot capture
- System control
- File system operations

---

## Code Quality Notes

### Best Practices Used
- Functional components with hooks
- Error handling with try-catch
- Loading states for async operations
- Responsive design with Tailwind
- Clean code with proper formatting
- Meaningful variable names
- Component separation for reusability

### Performance Optimizations
- Lazy loading of components
- Efficient state updates
- Debounced search (if needed)
- Memoization for expensive computations

### Security Considerations
- CORS enabled for API
- Environment variables for API keys
- Input validation on backend
- No hardcoded sensitive data

---

## References

### Inspiration
- [kishanrajput23/Jarvis-Desktop-Voice-Assistant](https://github.com/kishanrajput23/Jarvis-Desktop-Voice-Assistant)
- Material Design 3 Guidelines
- Web Speech API Documentation
- Three.js Documentation

### Libraries Used
- React - UI framework
- Three.js - 3D graphics
- Framer Motion - Animations
- Tailwind CSS - Styling
- Flask - Backend API
- Groq - AI API

---

## License

MIT License

---

## Contact & Support

For issues or questions, please refer to the project repository or contact the development team.

---

**Report Generated:** April 14, 2026  
**Project Status:** Active Development  
**Last Review:** Complete
