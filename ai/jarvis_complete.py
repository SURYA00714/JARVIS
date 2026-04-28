#!/usr/bin/env python3
"""
JARVIS Complete Desktop Application
Full integration with AI APIs, voice, and Iron Man-style interface
"""

import tkinter as tk
from tkinter import messagebox, scrolledtext
import tkinter.ttk as ttk
import threading
import time
import queue
import os
from datetime import datetime
from dotenv import load_dotenv
import math
import json
import requests

# Voice components (optional)
VOICE_AVAILABLE = False
try:
    import speech_recognition as sr
    import pyttsx3
    VOICE_AVAILABLE = True
except ImportError:
    print("Voice components not available")

# AI API imports
try:
    from groq import Groq
    GROQ_AVAILABLE = True
except ImportError:
    GROQ_AVAILABLE = False

try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

class ParticleCanvas(tk.Canvas):
    """Iron Man-style particle sphere visualization"""
    
    def __init__(self, parent, width=400, height=400):
        super().__init__(parent, width=width, height=height, bg='black')
        self.width = width
        self.height = height
        self.particles = []
        self.running = True
        self.speaking = False
        self.thinking = False
        
        # Create particles in 3D sphere formation
        num_particles = 80
        for i in range(num_particles):
            theta = (i / num_particles) * 2 * math.pi
            phi = ((i % 8) / 8) * math.pi
            radius = 80
            
            x = width // 2 + radius * 0.5 * math.sin(phi) * math.cos(theta)
            y = height // 2 + radius * 0.5 * math.sin(phi) * math.sin(theta)
            
            self.particles.append({
                'x': x,
                'y': y,
                'base_x': x,
                'base_y': y,
                'vx': (i - 40) * 0.1,
                'vy': (i - 40) * 0.1,
                'size': 2 + (i % 3),
                'color': self.get_particle_color(i)
            })
        
        self.animate()
    
    def get_particle_color(self, index):
        colors = ['#00ffff', '#0080ff', '#ff8000', '#00ff00', '#ff00ff', '#ffffff']
        return colors[index % len(colors)]
    
    def animate(self):
        if not self.running:
            return
        
        self.delete("all")
        current_time = time.time()
        
        for particle in self.particles:
            offset_x = math.sin(current_time + particle['vx']) * 8
            offset_y = math.cos(current_time + particle['vy']) * 8
            
            particle['x'] = particle['base_x'] + offset_x
            particle['y'] = particle['base_y'] + offset_y
            
            x, y = particle['x'], particle['y']
            size = particle['size']
            
            if self.speaking:
                color = '#ff8000'
                size = particle['size'] * 1.8
            elif self.thinking:
                color = '#00ff00'
                size = particle['size'] * 1.4
            else:
                color = particle['color']
            
            self.create_oval(x - size, y - size, x + size, y + size, fill=color, outline=color)
            
            if self.speaking:
                self.create_oval(x - size * 1.5, y - size * 1.5, x + size * 1.5, y + size * 1.5, fill='', outline=color, width=1)
        
        # Connections
        for i, p1 in enumerate(self.particles):
            for p2 in self.particles[i+1:]:
                dist = ((p1['x'] - p2['x'])**2 + (p1['y'] - p2['y'])**2)**0.5
                if dist < 35:
                    line_color = '#ff8000' if self.speaking else '#404040'
                    self.create_line(p1['x'], p1['y'], p2['x'], p2['y'], fill=line_color, width=1)
        
        self.after(40, self.animate)
    
    def set_speaking(self, speaking):
        self.speaking = speaking
    
    def set_thinking(self, thinking):
        self.thinking = thinking

class CompleteJARVISAI:
    """Complete JARVIS AI with direct API integration"""
    
    def __init__(self):
        load_dotenv()
        
        self.groq_api_key = os.environ.get("GROQ_API_KEY")
        self.openai_api_key = os.environ.get("OPENAI_API_KEY")
        
        self.groq_client = None
        self.openai_client = None
        
        # Initialize Groq
        if self.groq_api_key and GROQ_AVAILABLE:
            try:
                self.groq_client = Groq(api_key=self.groq_api_key)
                print("Groq AI initialized")
            except Exception as e:
                print(f"Groq initialization failed: {e}")
        
        # Initialize OpenAI
        if self.openai_api_key and OPENAI_AVAILABLE:
            try:
                self.openai_client = openai.OpenAI(api_key=self.openai_api_key)
                print("OpenAI initialized")
            except Exception as e:
                print(f"OpenAI initialization failed: {e}")
        
        # Conversation context
        self.conversation_history = []
    
    def process_user_input(self, user_input):
        """Process user input with AI"""
        self.conversation_history.append({"role": "user", "content": user_input})
        
        # Try Groq first with working model
        if self.groq_client:
            try:
                response = self.groq_client.chat.completions.create(
                    messages=[
                        {"role": "system", "content": "You are JARVIS, a helpful AI assistant. Be concise and helpful."},
                    ] + self.conversation_history[-10:],
                    model="llama-3.1-8b-instant",
                    temperature=0.7,
                    max_tokens=1024
                )
                response_text = response.choices[0].message.content
                self.conversation_history.append({"role": "assistant", "content": response_text})
                return response_text
            except Exception as e:
                print(f"Groq error: {e}")
        
        # Try OpenAI as fallback
        if self.openai_client:
            try:
                response = self.openai_client.chat.completions.create(
                    messages=[
                        {"role": "system", "content": "You are JARVIS, a helpful AI assistant. Be concise and helpful."},
                    ] + self.conversation_history[-10:],
                    model="gpt-3.5-turbo",
                    temperature=0.7,
                    max_tokens=1024
                )
                response_text = response.choices[0].message.content
                self.conversation_history.append({"role": "assistant", "content": response_text})
                return response_text
            except Exception as e:
                print(f"OpenAI error: {e}")
        
        # Fallback response
        return "I apologize, but I'm having trouble connecting to the AI services. Please check your API keys and internet connection."

class JarvisCompleteApp:
    """Complete JARVIS Desktop Application"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("JARVIS - Complete Desktop Assistant")
        self.root.geometry("1000x750")
        self.root.configure(bg='#0a0a0a')
        
        # Initialize AI
        self.jarvis_ai = CompleteJARVISAI()
        
        # Voice system
        self.voice_engine = None
        self.recognizer = None
        self.microphone = None
        self.voice_enabled = False
        
        # Voice and Language Settings
        self.current_language = "English"
        self.current_voice = "Default"
        self.current_voice_id = None  # Store specific voice ID
        self.voice_rate = 150
        self.voice_volume = 1.0
        
        # Supported languages with eSpeak-ng language codes for offline support
        self.languages = {
            "English": "en",
            "Tamil": "ta",
            "Malayalam": "ml",
            "Telugu": "te",
            "Kannada": "kn"
        }
        
        # eSpeak-ng is the best offline/local solution for multi-language support
        # It requires: pip install espeak-ng
        
        # Voice profiles
        self.voice_profiles = {
            "Default": {"gender": "neutral", "style": "normal"},
            "JARVIS Male": {"gender": "male", "style": "robotic"},
            "JARVIS Female": {"gender": "female", "style": "robotic"},
            "Professional Male": {"gender": "male", "style": "professional"},
            "Professional Female": {"gender": "female", "style": "professional"},
            "Friendly Male": {"gender": "male", "style": "friendly"},
            "Friendly Female": {"gender": "female", "style": "friendly"}
        }
        
        if VOICE_AVAILABLE:
            try:
                # Initialize voice synthesis first (doesn't need microphone)
                self.voice_engine = pyttsx3.init()
                voices = self.voice_engine.getProperty('voices')
                
                # Try to find a good voice
                voice_found = False
                for voice in voices:
                    if 'david' in voice.name.lower() or 'male' in voice.gender.lower():
                        self.voice_engine.setProperty('voice', voice.id)
                        voice_found = True
                        break
                
                # If no male voice found, use the first available
                if not voice_found and voices:
                    self.voice_engine.setProperty('voice', voices[0].id)
                
                self.voice_engine.setProperty('rate', 150)
                self.voice_engine.setProperty('volume', 1.0)  # Maximum volume
                self.voice_enabled = True
                print(f"Voice synthesis initialized with {len(voices)} voices at maximum volume")
                
                # Test voice synthesis
                try:
                    self.voice_engine.say("Voice synthesis test")
                    self.voice_engine.runAndWait()
                    print("Voice synthesis test successful")
                except Exception as voice_test_error:
                    print(f"Voice synthesis test failed: {voice_test_error}")
                    self.voice_enabled = False
                
                # Now try to initialize voice recognition (optional)
                self.recognizer = sr.Recognizer()
                mics = sr.Microphone.list_microphone_names()
                if mics:
                    self.microphone = sr.Microphone()
                    with self.microphone as source:
                        self.recognizer.adjust_for_ambient_noise(source, duration=1)
                    print(f"Voice recognition initialized with {len(mics)} microphones")
                else:
                    print("No microphone found - voice recognition disabled")
                    
            except Exception as e:
                print(f"Voice system failed: {e}")
                self.voice_enabled = False
        
        # State
        self.listening = False
        self.responding = False
        self.conversation_history = []
        self.response_queue = queue.Queue()
        
        # Create UI
        self.create_ui()
        
        # Start background tasks
        self.start_background_tasks()
        
        # Welcome message
        welcome = "JARVIS online. Full AI integration active. All systems operational. How may I assist you?"
        self.add_conversation("JARVIS", welcome)
    
    def create_ui(self):
        main_frame = tk.Frame(self.root, bg='#1a1a2e')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Header
        header_frame = tk.Frame(main_frame, bg='#2d2d44')
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(header_frame, text="JARVIS", font=("Arial", 24, "bold"), fg='#00ffff', bg='#2d2d44').pack(side=tk.LEFT, padx=15, pady=10)
        
        # Status indicators
        ai_status = "Groq AI" if self.jarvis_ai.groq_client else ("OpenAI" if self.jarvis_ai.openai_client else "No AI")
        tk.Label(header_frame, text=f"AI: {ai_status}", font=("Arial", 10), fg='#00ff00', bg='#2d2d44').pack(side=tk.RIGHT, padx=15, pady=10)
        
        # Main content
        content_frame = tk.Frame(main_frame, bg='#1a1a2e')
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left panel
        left_panel = tk.Frame(content_frame, bg='#2d2d44', relief=tk.RAISED, bd=2)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Particle canvas
        canvas_frame = tk.Frame(left_panel, bg='#000000', relief=tk.SUNKEN, bd=2)
        canvas_frame.pack(padx=10, pady=10)
        
        self.particle_canvas = ParticleCanvas(canvas_frame, width=400, height=300)
        self.particle_canvas.pack(padx=2, pady=2)
        
        # Status
        self.status_label = tk.Label(left_panel, text="Status: Ready", font=("Arial", 12, "bold"), fg='#00ff00', bg='#2d2d44')
        self.status_label.pack(pady=10)
        
        # Buttons
        button_frame = tk.Frame(left_panel, bg='#2d2d44')
        button_frame.pack(pady=15, padx=10)
        
        buttons = [
            ("Test Voice", self.test_voice, "#ff6600"),
            ("Settings", self.show_settings, "#666666"),
            ("Save Chat", self.save_conversation, "#009900"),
            ("Voice Settings", self.show_voice_settings, "#9932cc")
        ]
        
        for i, (text, command, color) in enumerate(buttons):
            tk.Button(button_frame, text=text, command=command, bg=color, fg='white',
                    font=("Arial", 10, "bold"), padx=15, pady=8).grid(row=0, column=i, padx=3, pady=3)
        
        # Quick commands
        quick_frame = tk.Frame(left_panel, bg='#2d2d44')
        quick_frame.pack(pady=10, padx=10)
        
        tk.Label(quick_frame, text="Quick Commands:", font=("Arial", 10, "bold"), fg='#00ffff', bg='#2d2d44').pack(anchor=tk.W)
        
        commands = ["Hello", "Time", "Status", "Help"]
        cmd_frame = tk.Frame(quick_frame, bg='#2d2d44')
        cmd_frame.pack(pady=5)
        
        for cmd in commands:
            tk.Button(cmd_frame, text=cmd, command=lambda c=cmd: self.send_text_command(c),
                    bg='#444466', fg='white', font=("Arial", 9), padx=10, pady=5).grid(row=0, column=commands.index(cmd), padx=2)
        
        # Right panel
        right_panel = tk.Frame(content_frame, bg='#2d2d44', relief=tk.RAISED, bd=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        tk.Label(right_panel, text="Conversation Log", font=("Arial", 14, "bold"), fg='#00ffff', bg='#2d2d44').pack(pady=10)
        
        self.conversation_text = scrolledtext.ScrolledText(right_panel, width=50, height=25, bg='#000000', fg='#ffffff',
                                                           font=("Arial", 10), wrap=tk.WORD)
        self.conversation_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        # Input area
        input_frame = tk.Frame(right_panel, bg='#2d2d44')
        input_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.input_field = tk.Entry(input_frame, font=("Arial", 11), bg='#444466', fg='white', insertbackground='white')
        self.input_field.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.input_field.bind('<Return>', self.send_text)
        
        tk.Button(input_frame, text="Send", command=self.send_text, bg='#0066ff', fg='white',
                font=("Arial", 11, "bold"), padx=20, pady=8).pack(side=tk.RIGHT)
    
    def start_background_tasks(self):
        threading.Thread(target=self.process_responses, daemon=True).start()
        if VOICE_AVAILABLE:
            threading.Thread(target=self.monitor_voice, daemon=True).start()
    
    def toggle_listening(self):
        if not self.listening:
            self.start_listening()
        else:
            self.stop_listening()
    
    def start_listening(self):
        self.listening = True
        self.listen_button.config(text="Stop Voice", bg='#ff4444')
        self.status_label.config(text="Status: Listening...")
        self.particle_canvas.set_speaking(True)
    
    def stop_listening(self):
        self.listening = False
        self.listen_button.config(text="Start Voice", bg='#0080ff')
        self.status_label.config(text="Status: Ready")
        self.particle_canvas.set_speaking(False)
    
    def monitor_voice(self):
        wake_word = os.environ.get('WAKE_WORD', 'jarvis').lower()
        while True:
            if self.listening and self.voice_enabled and self.microphone:
                try:
                    with self.microphone as source:
                        audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=5)
                    
                    text = self.recognizer.recognize_google(audio).lower()
                    if wake_word in text:
                        command = text.replace(wake_word, "").strip()
                        if command:
                            self.process_command(command)
                        else:
                            self.respond("Yes, sir? How can I help you?")
                except sr.WaitTimeoutError:
                    continue
                except sr.UnknownValueError:
                    continue
                except Exception as e:
                    print(f"Voice error: {e}")
                    time.sleep(0.1)
            else:
                time.sleep(0.1)
    
    def send_text(self, event=None):
        """Send text input to JARVIS"""
        text = self.input_field.get().strip()
        if text:
            self.input_field.delete(0, tk.END)
            self.process_command(text)
    
    def send_text_command(self, command):
        if command:
            self.input_field.delete(0, tk.END)
            self.input_field.insert(0, command)
            self.send_text()
    
    def process_command(self, command):
        print(f"Processing: {command}")
        self.status_label.config(text="Status: Thinking...")
        self.particle_canvas.set_thinking(True)
        
        try:
            response = self.jarvis_ai.process_user_input(command)
            self.respond(response)
        except Exception as e:
            error_msg = f"I apologize, but I encountered an error: {str(e)}"
            print(f"Error: {e}")
            self.respond(error_msg)
    
    def respond(self, text):
        """Respond to user"""
        print(f"JARVIS: {text}")
        self.add_conversation("JARVIS", text)
        self.response_queue.put(text)
        self.status_label.config(text="Status: Responding...")
        self.particle_canvas.set_speaking(True)
        
        self.responding = True
        try:
            # Use eSpeak-ng for multi-language support (offline solution)
            try:
                import subprocess
                lang_code = self.languages.get(self.current_language, "en")
                
                # Build eSpeak-ng command
                cmd = f'espeak-ng -v {lang_code} -s {self.voice_rate} -a {int(self.voice_volume * 100)} "{text}"'
                subprocess.run(cmd, shell=True, check=True)
                print(f"eSpeak-ng: Success (Language: {self.current_language})")
                
            except Exception as e:
                print(f"eSpeak-ng error: {e}")
                # Fallback to Windows Speech API for English
                try:
                    import win32com.client
                    speaker = win32com.client.Dispatch("SAPI.SpVoice")
                    
                    if self.current_voice_id:
                        try:
                            voices = speaker.GetVoices()
                            for voice in voices:
                                voice_desc = voice.GetDescription()
                                if self.current_voice_id in voice_desc or "Zira" in voice_desc:
                                    speaker.Voice = voice
                                    print(f"Applied voice: {voice_desc}")
                                    break
                        except Exception as e:
                            print(f"Voice selection error: {e}")
                    
                    speaker.Speak(text)
                    print("Windows Speech API: Success")
                    
                except Exception as e:
                    print(f"Windows Speech API error: {e}")
                    # Final fallback to pyttsx3
                    try:
                        engine = pyttsx3.init()
                        engine.say(text)
                        engine.runAndWait()
                        print("pyttsx3 fallback: Success")
                    except:
                        pass
            
        except Exception as e:
            print(f"Speech error: {e}")
            # Final fallback to pyttsx3
            try:
                engine = pyttsx3.init()
                engine.say(text)
                engine.runAndWait()
                print("pyttsx3 final fallback: Success")
            except:
                pass
        finally:
            self.responding = False
            self.status_label.config(text="Status: Ready")
            self.particle_canvas.set_speaking(False)
    
    def add_conversation(self, speaker, text):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.conversation_text.insert(tk.END, f"[{timestamp}] {speaker}:\n", "timestamp")
        self.conversation_text.insert(tk.END, f"{text}\n\n")
        self.conversation_text.tag_config("timestamp", foreground="#00ffff")
        self.conversation_text.see(tk.END)
        
        self.conversation_history.append({'speaker': speaker, 'text': text, 'timestamp': timestamp})
    
    def process_responses(self):
        while True:
            try:
                self.response_queue.get(timeout=0.1)
            except queue.Empty:
                continue
            except Exception as e:
                print(f"Response error: {e}")
    
    def save_conversation(self):
        """Save conversation to file"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"jarvis_conversation_{timestamp}.txt"
            with open(filename, 'w') as f:
                for entry in self.conversation_history:
                    f.write(f"[{entry['timestamp']}] {entry['speaker']}:\n")
                    f.write(f"{entry['text']}\n\n")
            messagebox.showinfo("Saved", f"Conversation saved to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save: {e}")
    
    def test_voice(self):
        """Test voice synthesis with multiple methods"""
        self.status_label.config(text="Status: Testing Voice...")
        self.particle_canvas.set_speaking(True)
        
        test_results = []
        
        # Method 1: Try pyttsx3
        try:
            if not self.voice_engine:
                self.voice_engine = pyttsx3.init()
                voices = self.voice_engine.getProperty('voices')
                if voices:
                    self.voice_engine.setProperty('voice', voices[0].id)
                self.voice_engine.setProperty('rate', 150)
                self.voice_engine.setProperty('volume', 1.0)
                self.voice_enabled = True
            
            if self.voice_engine:
                self.voice_engine.say("Test one. This is JARVIS voice synthesis.")
                self.voice_engine.runAndWait()
                test_results.append("✅ pyttsx3: Working")
            else:
                test_results.append("❌ pyttsx3: Not available")
        except Exception as e:
            test_results.append(f"❌ pyttsx3: Failed - {str(e)[:50]}")
        
        # Method 2: Try Windows winsound
        try:
            import winsound
            winsound.Beep(1000, 500)  # Frequency, Duration
            test_results.append("✅ Windows winsound: Working (beep test)")
        except Exception as e:
            test_results.append(f"❌ Windows winsound: Failed - {str(e)[:50]}")
        
        # Method 3: Try Windows speech API
        try:
            import win32com.client
            speaker = win32com.client.Dispatch("SAPI.SpVoice")
            speaker.Speak("Test two. This is Windows speech API.")
            test_results.append("✅ Windows Speech API: Working")
        except Exception as e:
            test_results.append(f"❌ Windows Speech API: Failed - {str(e)[:50]}")
        
        self.particle_canvas.set_speaking(False)
        self.status_label.config(text="Status: Ready")
        
        # Show results
        result_message = "Voice Test Results:\n\n" + "\n".join(test_results)
        result_message += "\n\nIf none of these worked, check:\n"
        result_message += "- Windows volume settings (click speaker icon in taskbar)\n"
        result_message += "- Audio device selection in Windows Sound Settings\n"
        result_message += "- Speaker connection and power\n"
        result_message += "- Windows Audio Service is running"
        
        messagebox.showinfo("Voice Test Results", result_message)
    
    def show_voice_settings(self):
        """Show voice and language settings dialog with professional scrollable layout"""
        voice_settings = tk.Toplevel(self.root)
        voice_settings.title("JARVIS Voice & Language Settings")
        voice_settings.geometry("600x550")
        voice_settings.configure(bg='#0a0a0a')
        voice_settings.transient(self.root)
        voice_settings.grab_set()
        
        # Professional header
        header_frame = tk.Frame(voice_settings, bg='#1a1a2e', height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="🎤 Voice & Language Settings", font=("Arial", 16, "bold"), 
                fg='#9932cc', bg='#1a1a2e').pack(pady=15)
        
        # Scrollable content area
        canvas = tk.Canvas(voice_settings, bg='#0a0a0a', highlightthickness=0)
        scrollbar = tk.Scrollbar(voice_settings, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#0a0a0a')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=(20, 0), pady=20)
        scrollbar.pack(side="right", fill="y", padx=(0, 20), pady=20)
        
        # Content with professional styling
        content_frame = tk.Frame(scrollable_frame, bg='#0a0a0a', padx=10, pady=10)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Section styling function
        def create_section(parent, title, icon):
            section_frame = tk.Frame(parent, bg='#1a1a2e', relief=tk.FLAT, bd=1)
            section_frame.pack(fill=tk.X, pady=(0, 15), ipady=10)
            
            header = tk.Frame(section_frame, bg='#1a1a2e')
            header.pack(fill=tk.X, padx=15, pady=(0, 10))
            
            tk.Label(header, text=f"{icon} {title}", font=("Arial", 12, "bold"), 
                    fg='#00ffff', bg='#1a1a2e').pack(side=tk.LEFT)
            
            return section_frame
        
        # Language Section
        lang_section = create_section(content_frame, "Language Selection", "🌍")
        lang_content = tk.Frame(lang_section, bg='#1a1a2e')
        lang_content.pack(fill=tk.X, padx=15)
        
        tk.Label(lang_content, text="Select Language:", font=("Arial", 10), fg='white', bg='#1a1a2e').pack(anchor=tk.W)
        
        lang_var = tk.StringVar(value=self.current_language)
        lang_combo = ttk.Combobox(lang_content, textvariable=lang_var, values=list(self.languages.keys()), 
                               state="readonly", font=("Arial", 10))
        lang_combo.pack(fill=tk.X, pady=(5, 0))
        
        # Voice Profile Section
        voice_section = create_section(content_frame, "Voice Profile", "🎭")
        voice_content = tk.Frame(voice_section, bg='#1a1a2e')
        voice_content.pack(fill=tk.X, padx=15)
        
        tk.Label(voice_content, text="Voice Profile:", font=("Arial", 10), fg='white', bg='#1a1a2e').pack(anchor=tk.W)
        
        voice_var = tk.StringVar(value=self.current_voice)
        voice_combo = ttk.Combobox(voice_content, textvariable=voice_var, values=list(self.voice_profiles.keys()),
                                state="readonly", font=("Arial", 10))
        voice_combo.pack(fill=tk.X, pady=(5, 0))
        
        # Available voices display
        try:
            available_voices = pyttsx3.init().getProperty('voices')
            voice_list = [v.name for v in available_voices]
            
            tk.Label(voice_content, text=f"Available Voices:", font=("Arial", 9, "bold"), 
                    fg='#00ffff', bg='#1a1a2e').pack(anchor=tk.W, pady=(10, 5))
            
            for voice_name in voice_list:
                tk.Label(voice_content, text=f"• {voice_name}", font=("Arial", 9), 
                        fg='#808080', bg='#1a1a2e').pack(anchor=tk.W)
            
            # Direct voice selection
            tk.Label(voice_content, text="Select Specific Voice:", font=("Arial", 10, "bold"), 
                    fg='white', bg='#1a1a2e').pack(anchor=tk.W, pady=(15, 5))
            
            specific_voice_var = tk.StringVar(value=voice_list[0] if voice_list else "None")
            specific_voice_combo = ttk.Combobox(voice_content, textvariable=specific_voice_var, 
                                           values=voice_list, state="readonly", font=("Arial", 10))
            specific_voice_combo.pack(fill=tk.X, pady=(5, 0))
            
        except Exception as e:
            print(f"Error getting available voices: {e}")
        
        # Voice Speed Section
        speed_section = create_section(content_frame, "Voice Speed", "⚡")
        speed_content = tk.Frame(speed_section, bg='#1a1a2e')
        speed_content.pack(fill=tk.X, padx=15)
        
        tk.Label(speed_content, text="Voice Speed:", font=("Arial", 10), fg='white', bg='#1a1a2e').pack(anchor=tk.W)
        
        rate_var = tk.IntVar(value=self.voice_rate)
        rate_scale = tk.Scale(speed_content, from_=50, to=300, orient=tk.HORIZONTAL, variable=rate_var,
                           bg='#1a1a2e', fg='white', highlightthickness=0, troughcolor='#2a2a4e')
        rate_scale.pack(fill=tk.X, pady=(5, 0))
        
        # Voice Volume Section
        volume_section = create_section(content_frame, "Voice Volume", "🔊")
        volume_content = tk.Frame(volume_section, bg='#1a1a2e')
        volume_content.pack(fill=tk.X, padx=15)
        
        tk.Label(volume_content, text="Voice Volume:", font=("Arial", 10), fg='white', bg='#1a1a2e').pack(anchor=tk.W)
        
        volume_var = tk.DoubleVar(value=self.voice_volume)
        volume_scale = tk.Scale(volume_content, from_=0.1, to=1.0, resolution=0.1, orient=tk.HORIZONTAL,
                             variable=volume_var, bg='#1a1a2e', fg='white', highlightthickness=0, troughcolor='#2a2a4e')
        volume_scale.pack(fill=tk.X, pady=(5, 0))
        
        # Button functions
        def apply_settings():
            self.current_language = lang_var.get()
            self.current_voice = voice_var.get()
            self.voice_rate = rate_var.get()
            self.voice_volume = volume_var.get()
            
            try:
                self.voice_engine = pyttsx3.init()
                voices = self.voice_engine.getProperty('voices')
                
                try:
                    specific_voice_name = specific_voice_var.get()
                    for voice in voices:
                        if voice.name == specific_voice_name:
                            self.voice_engine.setProperty('voice', voice.id)
                            self.current_voice_id = voice.id
                            break
                except:
                    voice_profile = self.voice_profiles[self.current_voice]
                    voice_found = False
                    
                    for voice in voices:
                        if voice_profile["gender"] == "female" and "female" in voice.name.lower():
                            self.voice_engine.setProperty('voice', voice.id)
                            self.current_voice_id = voice.id
                            voice_found = True
                            break
                        elif voice_profile["gender"] == "male" and "male" in voice.name.lower():
                            self.voice_engine.setProperty('voice', voice.id)
                            self.current_voice_id = voice.id
                            voice_found = True
                            break
                    
                    if not voice_found and voices:
                        self.voice_engine.setProperty('voice', voices[0].id)
                        self.current_voice_id = voices[0].id
                
                self.voice_engine.setProperty('rate', self.voice_rate)
                self.voice_engine.setProperty('volume', self.voice_volume)
                
                messagebox.showinfo("✓ Settings Applied", 
                                  f"Voice settings successfully updated:\n\n"
                                  f"Language: {self.current_language}\n"
                                  f"Voice: {self.current_voice}\n"
                                  f"Speed: {self.voice_rate}\n"
                                  f"Volume: {self.voice_volume}")
                voice_settings.destroy()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to apply settings: {e}")
        
        def test_current_settings():
            try:
                engine = pyttsx3.init()
                voices = engine.getProperty('voices')
                
                voice_profile = self.voice_profiles[voice_var.get()]
                voice_found = False
                
                for voice in voices:
                    if voice_profile["gender"] == "female" and "female" in voice.name.lower():
                        engine.setProperty('voice', voice.id)
                        voice_found = True
                        break
                    elif voice_profile["gender"] == "male" and "male" in voice.name.lower():
                        engine.setProperty('voice', voice.id)
                        voice_found = True
                        break
                
                if not voice_found and voices:
                    engine.setProperty('voice', voices[0].id)
                
                engine.setProperty('rate', rate_var.get())
                engine.setProperty('volume', volume_var.get())
                
                test_text = f"This is a test of {lang_var.get()} language with {voice_var.get()} voice profile."
                engine.say(test_text)
                engine.runAndWait()
                
            except Exception as e:
                messagebox.showerror("Test Failed", f"Voice test failed: {e}")
        
        # Professional button bar
        button_frame = tk.Frame(content_frame, bg='#0a0a0a')
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        buttons = [
            ("🎤 Test", test_current_settings, "#ff8800"),
            ("✓ Apply", apply_settings, "#0080ff"),
            ("✕ Cancel", voice_settings.destroy, "#404040")
        ]
        
        for text, command, color in buttons:
            tk.Button(button_frame, text=text, command=command, bg=color, fg='white',
                    font=("Arial", 10, "bold"), padx=20, pady=10, cursor='hand2',
                    relief=tk.FLAT).pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)
        
        # Info footer
        info_frame = tk.Frame(content_frame, bg='#1a1a2e', relief=tk.FLAT)
        info_frame.pack(fill=tk.X, pady=(20, 0), ipady=10)
        
        info_text = "🌍 Languages: English, Tamil, Malayalam, Telugu, Kannada (eSpeak-ng)\n"
        info_text += "🎭 Profiles: JARVIS, Professional, Friendly (Male/Female)\n"
        info_text += "ℹ️  Offline solution: eSpeak-ng (pip install espeak-ng)"
        
        tk.Label(info_frame, text=info_text, font=("Arial", 9), fg='#808080', 
                bg='#1a1a2e', justify=tk.LEFT).pack(padx=15)
    
    def show_settings(self):
        """Show settings dialog"""
        settings = tk.Toplevel(self.root)
        settings.title("JARVIS Settings")
        settings.geometry("450x400")
        settings.configure(bg='#0a0a0a')
        settings.transient(self.root)
        settings.grab_set()
        
        main_frame = tk.Frame(settings, bg='#0a0a0a', padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(main_frame, text="JARVIS Configuration", font=("Arial", 14, "bold"), fg='#00ffff', bg='#0a0a0a').pack(pady=(0, 20))
        
        tk.Label(main_frame, text=f"Groq AI: {'Connected' if self.jarvis_ai.groq_client else 'Not Connected'}", font=("Arial", 10), fg='white', bg='#0a0a0a').pack(anchor=tk.W, pady=5)
        tk.Label(main_frame, text=f"OpenAI AI: {'Connected' if self.jarvis_ai.openai_client else 'Not Connected'}", font=("Arial", 10), fg='white', bg='#0a0a0a').pack(anchor=tk.W, pady=5)
        tk.Label(main_frame, text=f"Voice Synthesis: {'Available' if self.voice_engine else 'Not Available'}", font=("Arial", 10), fg='white', bg='#0a0a0a').pack(anchor=tk.W, pady=5)
        tk.Label(main_frame, text=f"Voice Recognition: {'Available' if self.voice_enabled else 'Not Available'}", font=("Arial", 10), fg='white', bg='#0a0a0a').pack(anchor=tk.W, pady=5)
        
        tk.Button(main_frame, text="Test JARVIS", command=self.test_jarvis, bg='#0080ff', fg='white', font=("Arial", 11), pady=12).pack(pady=20)
        
        tk.Label(main_frame, text="Full JARVIS Desktop Application\n- Direct API Integration\n- Iron Man Interface\n- Voice Interaction\n- Conversation History", font=("Arial", 9), fg='#808080', bg='#0a0a0a', justify=tk.LEFT).pack(pady=10)
        
        tk.Button(main_frame, text="Close", command=settings.destroy, bg='#404040', fg='white', font=("Arial", 10)).pack()
    
    def test_jarvis(self):
        try:
            response = self.jarvis_ai.process_user_input("Hello, JARVIS. System status check.")
            messagebox.showinfo("Test Result", f"JARVIS Response:\n\n{response}")
        except Exception as e:
            messagebox.showerror("Test Failed", f"JARVIS test failed:\n\n{e}")
    
    def run(self):
        print("JARVIS Complete Desktop Application Started")
        print(f"AI: Groq={self.jarvis_ai.groq_client is not None}, OpenAI={self.jarvis_ai.openai_client is not None}")
        print(f"Voice: {VOICE_AVAILABLE}")
        self.root.mainloop()

def main():
    try:
        app = JarvisCompleteApp()
        app.run()
    except Exception as e:
        print(f"Application error: {e}")
        messagebox.showerror("Error", f"Failed to start JARVIS: {e}")

if __name__ == "__main__":
    main()
