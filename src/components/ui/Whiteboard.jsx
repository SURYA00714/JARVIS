import React, { useRef, useEffect, useState } from 'react';
import { motion } from 'framer-motion';

const Whiteboard = ({ isOpen, onClose }) => {
  const canvasRef = useRef(null);
  const [isDrawing, setIsDrawing] = useState(false);
  const [tool, setTool] = useState('pen'); // pen, eraser, line, rectangle, circle
  const [color, setColor] = useState('#99f7ff');
  const [lineWidth, setLineWidth] = useState(2);
  const [jarvisDrawing, setJarvisDrawing] = useState(false);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.strokeStyle = color;
    ctx.lineWidth = lineWidth;

    const handleMouseDown = (e) => {
      setIsDrawing(true);
      ctx.beginPath();
      ctx.moveTo(e.offsetX, e.offsetY);
    };

    const handleMouseMove = (e) => {
      if (!isDrawing) return;
      ctx.lineTo(e.offsetX, e.offsetY);
      ctx.stroke();
    };

    const handleMouseUp = () => {
      setIsDrawing(false);
      ctx.closePath();
    };

    canvas.addEventListener('mousedown', handleMouseDown);
    canvas.addEventListener('mousemove', handleMouseMove);
    canvas.addEventListener('mouseup', handleMouseUp);
    canvas.addEventListener('mouseleave', handleMouseUp);

    return () => {
      canvas.removeEventListener('mousedown', handleMouseDown);
      canvas.removeEventListener('mousemove', handleMouseMove);
      canvas.removeEventListener('mouseup', handleMouseUp);
      canvas.removeEventListener('mouseleave', handleMouseUp);
    };
  }, [color, lineWidth, tool]);

  const clearCanvas = () => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    ctx.clearRect(0, 0, canvas.width, canvas.height);
  };

  const saveCanvas = () => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const link = document.createElement('a');
    link.download = 'jarvis-whiteboard.png';
    link.href = canvas.toDataURL();
    link.click();
  };

  const jarvisDrawExample = () => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    
    setJarvisDrawing(true);
    
    // JARVIS draws a simple diagram
    ctx.strokeStyle = '#ff725e';
    ctx.lineWidth = 3;
    ctx.beginPath();
    
    let step = 0;
    const drawSteps = [
      () => { ctx.moveTo(100, 150); ctx.lineTo(200, 150); ctx.stroke(); },
      () => { ctx.moveTo(150, 100); ctx.lineTo(150, 200); ctx.stroke(); },
      () => { ctx.beginPath(); ctx.arc(150, 150, 30, 0, Math.PI * 2); ctx.stroke(); },
      () => { ctx.strokeStyle = '#99f7ff'; ctx.beginPath(); ctx.arc(300, 150, 50, 0, Math.PI * 2); ctx.stroke(); },
      () => { ctx.moveTo(250, 150); ctx.lineTo(350, 150); ctx.stroke(); },
      () => { ctx.moveTo(300, 100); ctx.lineTo(300, 200); ctx.stroke(); },
    ];
    
    const interval = setInterval(() => {
      if (step < drawSteps.length) {
        drawSteps[step]();
        step++;
      } else {
        clearInterval(interval);
        setJarvisDrawing(false);
      }
    }, 500);
  };

  if (!isOpen) return null;

  const tools = [
    { id: 'pen', icon: '✏️', label: 'Pen' },
    { id: 'eraser', icon: '🧹', label: 'Eraser' },
    { id: 'line', icon: '📏', label: 'Line' },
    { id: 'rectangle', icon: '⬜', label: 'Rectangle' },
    { id: 'circle', icon: '⭕', label: 'Circle' },
  ];

  const colors = [
    '#99f7ff', '#ff725e', '#00ff88', '#ffff00', '#ff00ff', '#ffffff', '#000000',
  ];

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      exit={{ opacity: 0, scale: 0.9 }}
      className="fixed inset-0 bg-black/80 backdrop-blur-sm flex items-center justify-center z-50"
    >
      <div className="bg-surface border border-outline rounded-lg w-[90%] h-[90%] flex flex-col">
        {/* Header */}
        <div className="p-4 border-b border-outline-variant flex items-center justify-between">
          <h2 className="text-lg font-semibold primary-glow font-space-grotesk">JARVIS Whiteboard</h2>
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={onClose}
            className="ghost-button text-xs"
          >
            ✕ Close
          </motion.button>
        </div>

        {/* Toolbar */}
        <div className="p-4 border-b border-outline-variant flex items-center gap-4 flex-wrap">
          {/* Tools */}
          <div className="flex items-center gap-2">
            <span className="text-xs text-on-surface-variant">Tools:</span>
            {tools.map((t) => (
              <motion.button
                key={t.id}
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.95 }}
                onClick={() => setTool(t.id)}
                className={`px-3 py-2 rounded text-sm ${
                  tool === t.id
                    ? 'bg-primary text-black'
                    : 'ghost-button'
                }`}
              >
                {t.icon} {t.label}
              </motion.button>
            ))}
          </div>

          {/* Colors */}
          <div className="flex items-center gap-2">
            <span className="text-xs text-on-surface-variant">Color:</span>
            {colors.map((c) => (
              <motion.button
                key={c}
                whileHover={{ scale: 1.1 }}
                whileTap={{ scale: 0.9 }}
                onClick={() => setColor(c)}
                className={`w-8 h-8 rounded border-2 ${
                  color === c ? 'border-primary' : 'border-outline-variant'
                }`}
                style={{ backgroundColor: c }}
              />
            ))}
          </div>

          {/* Line Width */}
          <div className="flex items-center gap-2">
            <span className="text-xs text-on-surface-variant">Size:</span>
            <input
              type="range"
              min="1"
              max="20"
              value={lineWidth}
              onChange={(e) => setLineWidth(parseInt(e.target.value))}
              className="w-24"
            />
            <span className="text-xs text-on-surface">{lineWidth}px</span>
          </div>

          {/* Actions */}
          <div className="flex items-center gap-2 ml-auto">
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={jarvisDrawExample}
              disabled={jarvisDrawing}
              className="ghost-button text-xs px-3 py-2"
            >
              🤖 JARVIS Draw
            </motion.button>
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={clearCanvas}
              className="ghost-button text-xs px-3 py-2"
            >
              🗑️ Clear
            </motion.button>
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              onClick={saveCanvas}
              className="ghost-button text-xs px-3 py-2"
            >
              💾 Save
            </motion.button>
          </div>
        </div>

        {/* Canvas */}
        <div className="flex-1 p-4">
          <canvas
            ref={canvasRef}
            width={1200}
            height={600}
            className="w-full h-full bg-black rounded border border-outline-variant cursor-crosshair"
          />
        </div>

        {/* Status */}
        {jarvisDrawing && (
          <div className="p-2 border-t border-outline-variant text-center text-xs text-primary animate-pulse">
            JARVIS is drawing on the whiteboard...
          </div>
        )}
      </div>
    </motion.div>
  );
};

export default Whiteboard;
