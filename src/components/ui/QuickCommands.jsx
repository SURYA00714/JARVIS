import React from 'react';
import { motion } from 'framer-motion';

const QuickCommands = ({ onCommand }) => {
  const commands = [
    { id: 'hello', label: 'Hello', icon: '👋' },
    { id: 'time', label: 'Time', icon: '⏰' },
    { id: 'status', label: 'Status', icon: '📊' },
    { id: 'help', label: 'Help', icon: '❓' },
    { id: 'weather', label: 'Weather', icon: '🌤️' },
    { id: 'news', label: 'News', icon: '📰' },
  ];

  return (
    <motion.footer
      initial={{ y: 50, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.5, delay: 0.3 }}
      className="fixed bottom-0 left-0 right-0 h-16 glass-panel border-t border-outline-variant flex items-center justify-center gap-4 px-6"
    >
      {commands.map((command, index) => (
        <motion.button
          key={command.id}
          initial={{ scale: 0, opacity: 0 }}
          animate={{ scale: 1, opacity: 1 }}
          transition={{ duration: 0.3, delay: 0.4 + index * 0.1 }}
          whileHover={{ 
            scale: 1.1,
            boxShadow: '0 0 20px rgba(0, 242, 255, 0.5)'
          }}
          whileTap={{ scale: 0.95 }}
          onClick={() => onCommand(command.label)}
          className="relative px-6 py-2 bg-primary/10 border border-primary/30 rounded-lg text-primary font-semibold hover:bg-primary/20 transition-all overflow-hidden group"
        >
          <span className="relative z-10 flex items-center gap-2">
            <span>{command.icon}</span>
            <span>{command.label}</span>
          </span>
          <motion.div
            className="absolute inset-0 bg-primary/20"
            initial={{ scale: 0, opacity: 0 }}
            whileHover={{ scale: 1, opacity: 1 }}
            transition={{ duration: 0.3 }}
          />
        </motion.button>
      ))}
    </motion.footer>
  );
};

export default QuickCommands;
