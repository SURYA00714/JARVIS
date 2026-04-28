# JARVIS AI Assistant - Modern Electron UI

A futuristic AI assistant desktop application inspired by Iron Man's JARVIS, built with React, Three.js, Electron, and a Python AI backend.

## 🎯 Features

- **3D Particle Sphere**: Interactive Three.js visualization that reacts to voice and processing states
- **Modern UI**: Glassmorphism design with neon blue/cyan accents
- **Smooth Animations**: Framer Motion powered transitions and micro-interactions
- **Voice Integration**: Multi-language support (English, Tamil, Malayalam, Telugu, Kannada)
- **AI Backend**: Powered by Groq AI and OpenAI
- **Real-time Chat**: Smooth chat interface with typing indicators
- **Customizable Settings**: Voice speed, volume, profile, and language selection

## 🛠️ Tech Stack

- **Frontend**: React.js
- **3D Visualization**: Three.js
- **Animations**: Framer Motion
- **Styling**: Tailwind CSS
- **Desktop Wrapper**: Electron.js
- **Backend**: Python Flask API
- **AI**: Groq AI + OpenAI

## 📋 Prerequisites

- Node.js (v16 or higher)
- Python (v3.8 or higher)
- npm or yarn
- pip

## 🚀 Installation

### 1. Install Node.js Dependencies

```bash
cd jarvis-electron
npm install
```

### 2. Install Python Dependencies

```bash
pip install flask flask-cors python-dotenv requests groq openai
```

### 3. Setup Environment Variables

Create a `.env` file in the parent directory with your API keys:

```env
GROQ_API_KEY=your_groq_api_key
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
GEMINI_API_KEY=your_gemini_api_key
```

## 🎮 Running the Application

### Start the Python API Server

```bash
npm run api
# or
python api_server.py
```

### Start the Electron Application (Development)

```bash
npm run dev
```

Then in a new terminal:

```bash
npm start
```

### Build for Production

```bash
npm run build
npm start
```

## 🎨 UI Components

### Header
- App title with animated status indicator
- System status (Online, Listening, Processing, Speaking)
- Settings and help buttons

### Center Core
- 3D animated particle sphere using Three.js
- Dynamic reactions based on state:
  - Pulses when speaking
  - Expands on user input
  - Idle slow rotation
- Smooth lighting and glow effects

### Chat Interface
- Chat bubbles with smooth fade-in animation
- Typing animation effect
- Timestamp display
- Scrollable conversation history
- Input box with Enter key support

### Settings Panel
- Voice speed slider (50-300 WPM)
- Volume slider (0.1-1.0)
- Voice profile dropdown
- Language selector (English, Tamil, Malayalam, Telugu, Kannada)
- Clean UI with icons

### Quick Commands
- Hello, Time, Status, Help buttons
- Hover glow animation
- Click ripple effect

## 🔧 API Endpoints

### POST /api/chat
Process user message and return AI response

**Request:**
```json
{
  "message": "Hello JARVIS",
  "settings": {
    "speed": 150,
    "volume": 1.0,
    "voice": "default",
    "language": "English"
  }
}
```

**Response:**
```json
{
  "response": "Hello! How can I assist you today?",
  "status": "success"
}
```

### GET /api/status
Get system status

### POST /api/voice/speak
Convert text to speech

### POST /api/settings
Update voice settings

## 🌍 Multi-Language Support

The application supports multiple languages via eSpeak-ng:

- English (en)
- Tamil (ta)
- Malayalam (ml)
- Telugu (te)
- Kannada (kn)

**Note**: Multi-language support requires eSpeak-ng installation:

```bash
# Windows
choco install espeak-ng

# Or download from: https://github.com/espeak-ng/espeak-ng/releases
```

## 📁 Project Structure

```
jarvis-electron/
├── src/
│   ├── components/
│   │   ├── 3d/
│   │   │   └── ParticleSphere.jsx
│   │   └── ui/
│   │       ├── Header.jsx
│   │       ├── ChatInterface.jsx
│   │       ├── SettingsPanel.jsx
│   │       └── QuickCommands.jsx
│   ├── App.jsx
│   ├── main.jsx
│   └── index.css
├── public/
├── api_server.py
├── main.js
├── package.json
├── vite.config.js
├── tailwind.config.js
└── index.html
```

## 🎯 Performance

- Optimized for 8GB RAM systems
- Lazy loading for components
- Optimized render loops in Three.js
- Avoids unnecessary re-renders

## 🔒 Privacy

- 100% offline voice synthesis (with eSpeak-ng)
- No data sent to external services for voice
- API keys stored locally in .env file

## 📝 License

MIT

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 🐛 Known Issues

- eSpeak-ng installation required for multi-language support
- Python backend must be running for AI functionality
- Voice recognition requires PyAudio (requires Microsoft C++ Build Tools)

## 🎯 Future Enhancements

- [ ] Voice recognition integration
- [ ] More 3D visualizations
- [ ] Custom themes
- [ ] Plugin system
- [ ] Mobile app version
