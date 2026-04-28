/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Stitch Design System Colors
        background: '#0e0e0e',
        surface: '#0e0e0e',
        'surface-container-lowest': '#000000',
        'surface-container-low': '#1a1a1a',
        'surface-container': '#222222',
        'surface-container-high': '#2a2a2a',
        'surface-dim': '#0a0a0a',
        'surface-bright': '#1e1e1e',
        primary: '#99f7ff',
        'primary-container': '#00f1fe',
        secondary: '#ff725e',
        'secondary-container': '#c00100',
        outline: 'rgba(153, 247, 255, 0.3)',
        'outline-variant': 'rgba(153, 247, 255, 0.15)',
        'on-surface': '#ffffff',
        'on-surface-variant': '#b0b0b0',
      },
      backdropBlur: {
        'glass': '30px',
        'glass-high': '40px',
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'glow': 'glow 2s ease-in-out infinite alternate',
        'breathing': 'breathing 2s ease-in-out infinite',
      },
      keyframes: {
        glow: {
          '0%': { boxShadow: '0 0 5px rgba(0, 242, 255, 0.3), 0 0 10px rgba(0, 242, 255, 0.2)' },
          '100%': { boxShadow: '0 0 20px rgba(0, 242, 255, 0.5), 0 0 30px rgba(0, 242, 255, 0.3)' },
        },
        breathing: {
          '0%, 100%': { opacity: '0.6', transform: 'scale(1)' },
          '50%': { opacity: '1', transform: 'scale(1.1)' },
        },
      },
      fontFamily: {
        'space-grotesk': ['Space Grotesk', 'sans-serif'],
        'inter': ['Inter', 'sans-serif'],
      },
      boxShadow: {
        'glow-primary': '0 0 20px 0px rgba(0, 242, 255, 0.15)',
        'glow-secondary': '0 0 20px 0px rgba(192, 1, 0, 0.15)',
      },
    },
  },
  plugins: [],
}
