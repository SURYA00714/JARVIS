import React, { useRef, useEffect, useState, useImperativeHandle, forwardRef } from 'react';
import { motion } from 'framer-motion';

const MiniWhiteboard = forwardRef((props, ref) => {
  const canvasRef = useRef(null);
  const [isDrawing, setIsDrawing] = useState(false);
  const [color, setColor] = useState('#99f7ff');
  const [lineWidth, setLineWidth] = useState(2);
  const [isExpanded, setIsExpanded] = useState(false);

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
  }, [color, lineWidth]);

  const clearCanvas = () => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    ctx.clearRect(0, 0, canvas.width, canvas.height);
  };

  const jarvisDrawDemo = () => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    
    ctx.strokeStyle = '#ff725e';
    ctx.lineWidth = 3;
    
    // Draw a smiley face
    ctx.beginPath();
    ctx.arc(150, 75, 50, 0, Math.PI * 2);
    ctx.stroke();
    
    ctx.beginPath();
    ctx.arc(130, 60, 5, 0, Math.PI * 2);
    ctx.stroke();
    
    ctx.beginPath();
    ctx.arc(170, 60, 5, 0, Math.PI * 2);
    ctx.stroke();
    
    ctx.beginPath();
    ctx.arc(150, 75, 30, 0.2 * Math.PI, 0.8 * Math.PI);
    ctx.stroke();
    
    ctx.strokeStyle = '#99f7ff';
    ctx.fillStyle = '#99f7ff';
    ctx.font = '14px Arial';
    ctx.fillText('JARVIS was here!', 95, 140);
  };

  // Expose drawing function to parent component
  useImperativeHandle(ref, () => ({
    jarvisDrawDemo,
    clearCanvas
  }));

  const colors = ['#99f7ff', '#ff725e', '#00ff88', '#ffff00', '#ffffff'];
  const width = isExpanded ? 300 : 280;
  const height = isExpanded ? 200 : 150;

  return (
    <div className="glass-panel p-3">
      <div className="flex items-center justify-between mb-2">
        <h3 className="text-sm font-semibold primary-glow font-space-grotesk">🎨 Mini Whiteboard</h3>
        <motion.button
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          onClick={() => setIsExpanded(!isExpanded)}
          className="text-xs text-primary hover:text-secondary"
        >
          {isExpanded ? '▼' : '▲'}
        </motion.button>
      </div>
      
      <div className="flex items-center gap-1 mb-2 flex-wrap">
        {colors.map((c) => (
          <button
            key={c}
            onClick={() => setColor(c)}
            className={`w-5 h-5 rounded border ${color === c ? 'border-white' : 'border-transparent'}`}
            style={{ backgroundColor: c }}
          />
        ))}
        <input
          type="range"
          min="1"
          max="10"
          value={lineWidth}
          onChange={(e) => setLineWidth(parseInt(e.target.value))}
          className="w-16 ml-2"
        />
      </div>

      <canvas
        ref={canvasRef}
        width={width}
        height={height}
        className="w-full bg-black rounded border border-outline-variant cursor-crosshair mb-2"
      />

      <div className="flex items-center gap-2">
        <motion.button
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          onClick={jarvisDrawDemo}
          className="text-xs bg-primary/20 text-primary px-2 py-1 rounded hover:bg-primary/30"
        >
          🤖 JARVIS Draw
        </motion.button>
        <motion.button
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          onClick={clearCanvas}
          className="text-xs text-on-surface-variant hover:text-on-surface"
        >
          Clear
        </motion.button>
      </div>
    </div>
  );
});

export default MiniWhiteboard;
