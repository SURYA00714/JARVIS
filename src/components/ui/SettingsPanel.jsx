import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';

const SettingsPanel = ({ settings, onSettingsChange, isOpen, onToggle, availableVoices = [] }) => {
  const [localSettings, setLocalSettings] = useState({
    speed: 150,
    volume: 1.0,
    voice: 'default',
    language: 'English',
    startupSound: true
  });

  const handleSpeedChange = (e) => {
    const value = parseInt(e.target.value);
    const updatedSettings = { ...localSettings, speed: value };
    setLocalSettings(updatedSettings);
    onSettingsChange(updatedSettings); // Apply immediately
  };

  const handleVolumeChange = (e) => {
    const value = parseFloat(e.target.value);
    const updatedSettings = { ...localSettings, volume: value };
    setLocalSettings(updatedSettings);
    onSettingsChange(updatedSettings); // Apply immediately
  };

  const handleVoiceChange = (e) => {
    const newVoice = e.target.value;
    if (newVoice === 'default') return; // Don't apply if it's the placeholder
    const updatedSettings = { ...localSettings, voice: newVoice };
    setLocalSettings(updatedSettings);
    onSettingsChange(updatedSettings); // Apply immediately
  };

  // Helper to check if a voice name is female
  const isFemaleVoice = (voiceName) => {
    if (!voiceName || voiceName === 'default') return false;
    const name = voiceName.toLowerCase();
    return name.includes('female') || 
           name.includes('woman') ||
           name.includes('zira') ||
           name.includes('samantha') ||
           name.includes('catherine') ||
           name.includes('victoria') ||
           name.includes('linda') ||
           name.includes('heera') ||
           name.includes('kalpana') ||
           name.includes('hazel') ||
           name.includes('libby') ||
           name.includes('sonia');
  };

  // Set female voice
  const setFemaleVoice = () => {
    console.log('Setting female voice. Available voices:', availableVoices.map(v => v.name));
    
    // Try to find a female voice by name patterns
    const femaleVoice = availableVoices.find(v => {
      const name = v.name.toLowerCase();
      return name.includes('female') || 
             name.includes('woman') ||
             name.includes('zira') ||
             name.includes('samantha') ||
             name.includes('catherine') ||
             name.includes('victoria') ||
             name.includes('linda') ||
             name.includes('heera') ||
             name.includes('kalpana') ||
             name.includes('hazel') ||
             name.includes('libby') ||
             name.includes('sonia') ||
             name.includes('anna') ||
             name.includes('emma') ||
             name.includes('grace') ||
             name.includes('amy') ||
             name.includes('mary') ||
             name.includes('jane');
    });
    
    if (femaleVoice) {
      console.log('Found female voice:', femaleVoice.name);
      const updatedSettings = { ...localSettings, voice: femaleVoice.name };
      setLocalSettings(updatedSettings);
      onSettingsChange(updatedSettings);
    } else if (availableVoices.length > 0) {
      // Fallback: use first available voice
      console.log('No female voice found, using first available:', availableVoices[0].name);
      const updatedSettings = { ...localSettings, voice: availableVoices[0].name };
      setLocalSettings(updatedSettings);
      onSettingsChange(updatedSettings);
    }
  };

  // Set male voice
  const setMaleVoice = () => {
    console.log('Setting male voice. Available voices:', availableVoices.map(v => v.name));
    
    // Try to find a male voice by name patterns
    const maleVoice = availableVoices.find(v => {
      const name = v.name.toLowerCase();
      return name.includes('male') || 
             name.includes('david') ||
             name.includes('daniel') ||
             name.includes('alex') ||
             name.includes('james') ||
             name.includes('mark') ||
             name.includes('george') ||
             name.includes('hemant') ||
             name.includes('joseph') ||
             name.includes('shaun') ||
             name.includes('john') ||
             name.includes('paul') ||
             name.includes('mike') ||
             name.includes('tom') ||
             name.includes('ben') ||
             name.includes('chris');
    });
    
    if (maleVoice) {
      console.log('Found male voice:', maleVoice.name);
      const updatedSettings = { ...localSettings, voice: maleVoice.name };
      setLocalSettings(updatedSettings);
      onSettingsChange(updatedSettings);
    } else if (availableVoices.length > 0) {
      // Fallback: use first available voice
      console.log('No male voice found, using first available:', availableVoices[0].name);
      const updatedSettings = { ...localSettings, voice: availableVoices[0].name };
      setLocalSettings(updatedSettings);
      onSettingsChange(updatedSettings);
    }
  };

  useEffect(() => {
    if (settings && Object.keys(settings).length > 0) {
      setLocalSettings(settings);
    }
  }, [settings]);

  const handleApply = () => {
    onSettingsChange(localSettings);
  };

  if (!isOpen) return null;

  return (
    <AnimatePresence>
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        exit={{ opacity: 0 }}
        className="fixed inset-0 bg-surface-dim/80 backdrop-blur-glass z-50 flex items-center justify-center p-4"
        onClick={onToggle}
      >
        <motion.div
          initial={{ scale: 0.9, opacity: 0 }}
          animate={{ scale: 1, opacity: 1 }}
          exit={{ scale: 0.9, opacity: 0 }}
          onClick={(e) => e.stopPropagation()}
          className="glass-panel w-full max-w-md rounded-lg"
        >
          <div className="p-6 border-b border-outline-variant flex items-center justify-between">
            <h2 className="text-xl font-semibold primary-glow font-space-grotesk">Voice Settings</h2>
            <motion.button
              whileHover={{ scale: 1.1 }}
              whileTap={{ scale: 0.9 }}
              onClick={onToggle}
              className="p-2 rounded-lg hover:bg-primary/10 transition-colors"
            >
              ✕
            </motion.button>
          </div>

          <div className="p-6 space-y-6">
            {/* Section 1: Voice Type - Two Clear Buttons */}
            <div className="space-y-3">
              <div className="flex items-center gap-2">
                <span className="text-lg">🎙️</span>
                <label className="text-base font-bold text-primary">Voice Type</label>
              </div>
              
              {/* Two Big Clear Buttons */}
              <div className="grid grid-cols-2 gap-3">
                {/* Female Button */}
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  onClick={setFemaleVoice}
                  className={`py-4 px-4 rounded-xl border-2 font-bold text-base transition-all ${
                    isFemaleVoice(localSettings.voice) 
                      ? 'bg-pink-500 border-pink-500 text-white shadow-lg shadow-pink-500/30' 
                      : 'bg-surface-container-low border-outline-variant text-on-surface hover:border-pink-500/50'
                  }`}
                >
                  <div className="flex flex-col items-center gap-1">
                    <span className="text-2xl">👩</span>
                    <span>Female</span>
                    <span className="text-xs font-normal opacity-80">
                      {isFemaleVoice(localSettings.voice) ? '✓ Active' : 'Click to select'}
                    </span>
                  </div>
                </motion.button>

                {/* Male Button */}
                <motion.button
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  onClick={setMaleVoice}
                  className={`py-4 px-4 rounded-xl border-2 font-bold text-base transition-all ${
                    !isFemaleVoice(localSettings.voice) && localSettings.voice !== 'default'
                      ? 'bg-blue-500 border-blue-500 text-white shadow-lg shadow-blue-500/30' 
                      : 'bg-surface-container-low border-outline-variant text-on-surface hover:border-blue-500/50'
                  }`}
                >
                  <div className="flex flex-col items-center gap-1">
                    <span className="text-2xl">👨</span>
                    <span>Male</span>
                    <span className="text-xs font-normal opacity-80">
                      {!isFemaleVoice(localSettings.voice) && localSettings.voice !== 'default' ? '✓ Active' : 'Click to select'}
                    </span>
                  </div>
                </motion.button>
              </div>

              {/* Current Voice Info */}
              <div className="p-3 bg-surface-container-low/50 rounded-lg border border-outline-variant/50">
                <p className="text-xs text-on-surface-variant mb-1">Current Voice:</p>
                <p className="text-sm font-medium text-on-surface">
                  {localSettings.voice !== 'default' ? localSettings.voice : 'Not selected'}
                </p>
              </div>
            </div>

            {/* Divider */}
            <div className="h-px bg-outline-variant/50" />

            {/* Section 2: Audio Preferences */}
            <div className="space-y-4">
              <div className="flex items-center gap-2">
                <span className="text-lg">🔊</span>
                <label className="text-base font-bold text-primary">Audio Settings</label>
              </div>

              {/* Volume Slider */}
              <div className="space-y-2">
                <div className="flex justify-between items-center">
                  <label className="text-sm font-medium text-on-surface">Volume Level</label>
                  <span className="text-sm font-bold text-primary bg-primary/10 px-2 py-1 rounded">{Math.round(localSettings.volume * 100)}%</span>
                </div>
                <input
                  type="range"
                  min="0"
                  max="1"
                  step="0.1"
                  value={localSettings.volume}
                  onChange={handleVolumeChange}
                  className="w-full h-3 bg-surface-container-low rounded-lg appearance-none cursor-pointer accent-primary-container"
                />
                <div className="flex justify-between text-xs text-on-surface-variant px-1">
                  <span>🔇 Mute</span>
                  <span>🔊 Max</span>
                </div>
              </div>

              {/* Speed Slider */}
              <div className="space-y-2">
                <div className="flex justify-between items-center">
                  <label className="text-sm font-medium text-on-surface">Speech Speed</label>
                  <span className="text-sm font-bold text-primary bg-primary/10 px-2 py-1 rounded">{localSettings.speed}</span>
                </div>
                <input
                  type="range"
                  min="50"
                  max="300"
                  value={localSettings.speed}
                  onChange={handleSpeedChange}
                  className="w-full h-3 bg-surface-container-low rounded-lg appearance-none cursor-pointer accent-primary-container"
                />
                <div className="flex justify-between text-xs text-on-surface-variant px-1">
                  <span>🐢 Slow</span>
                  <span>🐇 Fast</span>
                </div>
              </div>
            </div>

            {/* Divider */}
            <div className="h-px bg-outline-variant/50" />

            {/* Section 3: Startup Behavior - Most Noticeable */}
            <div className="space-y-3">
              <div className="flex items-center gap-2">
                <span className="text-lg">⚡</span>
                <label className="text-base font-bold text-primary">Startup Behavior</label>
              </div>

              {/* Startup Sound Toggle - Prominent */}
              <div className="flex items-center justify-between p-3 bg-surface-container-low/50 rounded-xl border-2 border-outline-variant hover:border-primary/50 transition-colors">
                <div className="flex items-center gap-3">
                  <span className="text-2xl">{localSettings.startupSound ? '🔔' : '🔕'}</span>
                  <div>
                    <label className="text-sm font-bold text-on-surface block">Startup Sound</label>
                    <span className="text-xs text-on-surface-variant">
                      {localSettings.startupSound ? '"Wake up daddy\'s home!"' : 'Silent startup'}
                    </span>
                  </div>
                </div>
                <motion.button
                  whileHover={{ scale: 1.1 }}
                  whileTap={{ scale: 0.9 }}
                  onClick={() => {
                    const updatedSettings = { ...localSettings, startupSound: !localSettings.startupSound };
                    setLocalSettings(updatedSettings);
                    onSettingsChange(updatedSettings); // Apply immediately
                  }}
                  className={`w-16 h-9 rounded-full p-1 transition-all duration-300 shadow-inner ${
                    localSettings.startupSound ? 'bg-green-500 shadow-green-500/30' : 'bg-surface-container-high shadow-inner'
                  }`}
                >
                  <motion.div
                    className="w-7 h-7 rounded-full bg-white shadow-lg flex items-center justify-center"
                    animate={{ x: localSettings.startupSound ? 28 : 0 }}
                    transition={{ type: 'spring', stiffness: 400, damping: 25 }}
                  >
                    <span className="text-xs">{localSettings.startupSound ? '✓' : '✕'}</span>
                  </motion.div>
                </motion.button>
              </div>
            </div>
          </div>

          <div className="p-6 border-t border-outline-variant flex gap-2">
            <motion.button
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
              onClick={handleApply}
              className="flex-1 py-3 plasma-button"
            >
              Apply
            </motion.button>
            <motion.button
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
              onClick={onToggle}
              className="flex-1 py-3 ghost-button"
            >
              Cancel
            </motion.button>
          </div>
        </motion.div>
      </motion.div>
    </AnimatePresence>
  );
};

export default SettingsPanel;
