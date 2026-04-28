import React from 'react';
import { motion } from 'framer-motion';

const Header = ({ status, isSpeaking, isListening, isProcessing, onTestVoice, onSaveChat, onOpenSettings, onOpenWhiteboard, onStopSpeaking }) => {
  const getStatusColor = () => {
    if (isProcessing) return 'text-secondary';
    if (isSpeaking) return 'text-primary';
    if (isListening) return 'text-primary-container';
    return 'text-primary';
  };

  const getStatusText = () => {
    if (isProcessing) return 'Processing...';
    if (isSpeaking) return 'Speaking';
    if (isListening) return 'Listening...';
    return 'Online';
  };

  return (
    <motion.header
      initial={{ y: -50, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.5 }}
      className="w-full h-16 glass-panel flex items-center justify-between px-6 border-b border-outline-variant"
    >
      <div className="flex items-center gap-4">
        <motion.div
          animate={{ 
            boxShadow: isSpeaking ? '0 0 20px rgba(0, 242, 255, 0.5)' : '0 0 10px rgba(0, 242, 255, 0.3)'
          }}
          className="w-10 h-10 rounded-full bg-primary/20 border-2 border-primary flex items-center justify-center"
        >
          <div className="w-6 h-6 rounded-full bg-primary-container animate-breathing" />
        </motion.div>
        <h1 className="text-2xl font-bold primary-glow tracking-wider font-space-grotesk">JARVIS</h1>
      </div>

      <div className="flex items-center gap-4">
        <motion.div
          animate={{
            scale: isProcessing || isSpeaking ? [1, 1.2, 1] : 1,
            opacity: isProcessing || isSpeaking ? [0.5, 1, 0.5] : 1
          }}
          transition={{ duration: 1, repeat: Infinity }}
          className="w-3 h-3 rounded-full bg-primary-container"
        />
        <span className={`text-sm font-semibold ${getStatusColor()}`}>
          {getStatusText()}
        </span>
      </div>

      <div className="flex items-center gap-2">
        <motion.button
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          onClick={onStopSpeaking}
          className={`plasma-button text-xs ${isSpeaking ? 'bg-red-500 hover:bg-red-600' : 'bg-gray-600 hover:bg-gray-700'}`}
        >
          🔇 Stop
        </motion.button>

        <motion.button
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          onClick={onTestVoice}
          className="plasma-button text-xs"
        >
          Test Voice
        </motion.button>

        <motion.button
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          onClick={onOpenWhiteboard}
          className="plasma-button text-xs bg-primary/20 border-primary"
        >
          📝 Whiteboard
        </motion.button>

        <motion.button
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          onClick={onOpenSettings}
          className="ghost-button text-xs text-secondary border-secondary/30 hover:border-secondary/50"
        >
          Voice Settings
        </motion.button>
      </div>
    </motion.header>
  );
};

export default Header;
