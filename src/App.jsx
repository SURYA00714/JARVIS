import React, { useState, useEffect, useRef } from 'react';
import Header from './components/ui/Header';
import ChatInterface from './components/ui/ChatInterface';
import SettingsPanel from './components/ui/SettingsPanel';
import Whiteboard from './components/ui/Whiteboard';
import ParticleSphere from './components/3d/ParticleSphere';
import { motion, AnimatePresence } from 'framer-motion';

function App() {
  const [status, setStatus] = useState('online');
  const [isSpeaking, setIsSpeaking] = useState(false);
  const [isListening, setIsListening] = useState(false);
  const [isProcessing, setIsProcessing] = useState(false);
  const [messages, setMessages] = useState([]);
  const [settingsOpen, setSettingsOpen] = useState(false);
  const [whiteboardOpen, setWhiteboardOpen] = useState(false);
  const [showInlineWhiteboard, setShowInlineWhiteboard] = useState(true);
  const whiteboardRef = useRef(null);
  const [availableVoices, setAvailableVoices] = useState([]);
  const [settings, setSettings] = useState({
    speed: 150,
    volume: 1.0,
    voice: 'default',
    language: 'English',
    startupSound: true
  });
  const [hasInteracted, setHasInteracted] = useState(false);

  // Load system voices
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

  // Play startup sound on app load (after user interaction)
  useEffect(() => {
    const handleInteraction = () => {
      setHasInteracted(true);
      if (settings.startupSound) {
        const audio = new Audio('/startup.mp3');
        audio.volume = settings.volume;
        audio.play().catch(err => console.log('Audio play failed:', err));
      }
    };

    // Add click listener to document
    document.addEventListener('click', handleInteraction, { once: true });
    
    return () => {
      document.removeEventListener('click', handleInteraction);
    };
  }, [settings.startupSound, settings.volume]);

  const getVoiceByName = (voiceName) => {
    if (!availableVoices || availableVoices.length === 0) return null;
    return availableVoices.find(v => v.name === voiceName);
  };

  const handleSendMessage = async (message) => {
    const userMessage = { id: Date.now(), sender: 'user', text: message, timestamp: new Date() };
    setMessages([...messages, userMessage]);
    setIsProcessing(true);
    
    try {
      // Call Python API
      const response = await fetch('http://localhost:5000/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message: message,
          settings: settings
        })
      });
      
      const data = await response.json();
      
      if (data.status === 'success') {
        const aiMessage = { 
          id: Date.now() + 1, 
          sender: 'jarvis', 
          text: data.response, 
          timestamp: new Date() 
        };
        setMessages(prev => [...prev, aiMessage]);
        
        // Trigger voice synthesis using Web Speech API
        if ('speechSynthesis' in window) {
          // Cancel any ongoing speech
          window.speechSynthesis.cancel();
          
          const utterance = new SpeechSynthesisUtterance(data.response);
          utterance.rate = settings.speed / 150;
          utterance.volume = settings.volume;
          
          // Apply selected voice
          const selectedVoice = getVoiceByName(settings.voice);
          if (selectedVoice) {
            utterance.voice = selectedVoice;
          }
          
          utterance.onstart = () => setIsSpeaking(true);
          utterance.onend = () => setIsSpeaking(false);
          utterance.onerror = (error) => {
            console.error('Speech synthesis error:', error);
            setIsSpeaking(false);
          };
          
          window.speechSynthesis.speak(utterance);
        }
      } else {
        throw new Error(data.error || 'Unknown error');
      }
    } catch (error) {
      console.error('API Error:', error);
      const errorMessage = { 
        id: Date.now() + 1, 
        sender: 'jarvis', 
        text: 'Error connecting to AI backend. Please ensure the API server is running.', 
        timestamp: new Date() 
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsProcessing(false);
    }
  };

  const handleQuickCommand = (command) => {
    handleSendMessage(command);
  };

  const handleSettingsChange = (newSettings) => {
    setSettings(newSettings);
  };

  const handleTestVoice = async () => {
    if ('speechSynthesis' in window) {
      // Cancel any ongoing speech
      window.speechSynthesis.cancel();
      
      const utterance = new SpeechSynthesisUtterance('This is a test of the voice system.');
      utterance.rate = settings.speed / 150;
      utterance.volume = settings.volume;
      
      // Apply selected voice
      const selectedVoice = getVoiceByName(settings.voice);
      if (selectedVoice) {
        utterance.voice = selectedVoice;
      }
      
      utterance.onstart = () => setIsSpeaking(true);
      utterance.onend = () => setIsSpeaking(false);
      utterance.onerror = (error) => {
        console.error('Speech synthesis error:', error);
        setIsSpeaking(false);
      };
      
      window.speechSynthesis.speak(utterance);
    } else {
      alert('Speech synthesis not supported in this browser');
    }
  };

  const handleSaveChat = () => {
    const chatText = messages.map(m => `[${m.timestamp.toLocaleTimeString()}] ${m.sender}: ${m.text}`).join('\n');
    const blob = new Blob([chatText], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `jarvis_conversation_${new Date().toISOString().slice(0,10)}.txt`;
    a.click();
    URL.revokeObjectURL(url);
  };

  const handleClearChat = () => {
    setMessages([]);
  };

  const handleStopSpeaking = () => {
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
      setIsSpeaking(false);
    }
  };

  return (
    <div className="w-full min-h-screen bg-surface-container-lowest font-inter">
      <Header 
        status={status}
        isSpeaking={isSpeaking}
        isListening={isListening}
        isProcessing={isProcessing}
        onTestVoice={handleTestVoice}
        onSaveChat={handleSaveChat}
        onOpenSettings={() => setSettingsOpen(true)}
        onOpenWhiteboard={() => setWhiteboardOpen(true)}
        onStopSpeaking={handleStopSpeaking}
      />

      <div className="flex flex-col lg:flex-row min-h-[calc(100vh-64px)] p-4 gap-4">
        {/* Main Content Area */}
        <motion.div
          initial={{ x: -300, opacity: 0 }}
          animate={{ x: 0, opacity: 1 }}
          transition={{ duration: 0.5 }}
          className="flex-1 h-full flex gap-4"
        >
          {/* Chat Interface with Particle Sphere */}
          <div className="flex-1 h-full flex gap-4">
            <ChatInterface
              messages={messages}
              onSendMessage={handleSendMessage}
              isProcessing={isProcessing}
              isSpeaking={isSpeaking}
              onStopSpeaking={handleStopSpeaking}
              onClearChat={handleClearChat}
            />
            {/* JARVIS Particle Sphere - positioned on right of conversation log */}
            <motion.div
              initial={{ scale: 0, opacity: 0 }}
              animate={{ scale: 1, opacity: 1 }}
              transition={{ duration: 0.5 }}
              className="w-48 h-48 flex-shrink-0 self-center"
            >
              <ParticleSphere
                isSpeaking={isSpeaking}
                isListening={isListening}
                isProcessing={isProcessing}
              />
            </motion.div>
          </div>
        </motion.div>
      </div>

      <AnimatePresence>
        {settingsOpen && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 bg-surface-dim/80 backdrop-blur-glass z-50"
            onClick={() => setSettingsOpen(false)}
          />
        )}
      </AnimatePresence>

      <AnimatePresence>
        {whiteboardOpen && (
          <Whiteboard
            isOpen={whiteboardOpen}
            onClose={() => setWhiteboardOpen(false)}
          />
        )}
      </AnimatePresence>

      <SettingsPanel
        settings={settings}
        onSettingsChange={handleSettingsChange}
        isOpen={settingsOpen}
        onToggle={() => setSettingsOpen(!settingsOpen)}
        availableVoices={availableVoices}
      />
    </div>
  );
}

export default App;
