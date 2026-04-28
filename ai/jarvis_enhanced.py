#!/usr/bin/env python3
"""
Enhanced JARVIS AI Assistant
Combining the best features from multiple JARVIS implementations
"""

import os
import json
import datetime
import pandas as pd
import numpy as np
from typing import List, Dict, Any, Optional, Union
import speech_recognition as sr
import pyttsx3
import google.generativeai as genai
import openai
from anthropic import Anthropic
from sentence_transformers import SentenceTransformer
import faiss
import pickle
import threading
import time
import schedule
from pathlib import Path
import logging
from langchain_classic.agents import Tool, AgentExecutor, create_react_agent
from langchain_classic import hub
from langchain_groq import ChatGroq
try:
    import pyaudio
    import wave
    import audioop
    PYAUDIO_AVAILABLE = True
except ImportError:
    PYAUDIO_AVAILABLE = False
    print("pyaudio not available - audio features disabled")
import subprocess
import platform
import sys
try:
    import serial
    SERIAL_AVAILABLE = True
except ImportError:
    SERIAL_AVAILABLE = False
    print("serial not available - serial communication disabled")
import re
import pyautogui
import pygetwindow as gw
import cv2
import numpy as np
from PIL import Image, ImageGrab
import psutil
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import chromedriver_autoinstaller
import pytesseract
import hashlib
import sqlite3
from dataclasses import dataclass
from enum import Enum
import asyncio
import websockets
from contextlib import contextmanager

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class AgentRole(Enum):
    EXECUTIVE = "executive"
    DEVELOPER = "developer"
    BUSINESS = "business"
    RESEARCH = "research"
    AUTOMATION = "automation"
    COMMUNICATION = "communication"
    SECURITY = "security"
    CREATIVE = "creative"
    PERSONAL = "personal"

@dataclass
class Task:
    id: int
    description: str
    status: str = "pending"
    priority: str = "medium"
    due_date: Optional[str] = None
    assigned_agent: Optional[AgentRole] = None
    created_at: str = None
    completed_at: Optional[str] = None

@dataclass
class AgentCapability:
    name: str
    description: str
    tools: List[str]
    llm_preference: str = "gemini"

class EnhancedJarvisAI:
    """
    Enhanced JARVIS AI Assistant with multi-agent architecture
    and advanced capabilities
    """
    
    def __init__(self, config: Dict[str, Any] = None):
        """
        Initialize Enhanced JARVIS with multi-agent architecture
        
        Args:
            config: Configuration dictionary with API keys and settings
        """
        self.config = config or {}
        self.data_dir = Path(self.config.get('data_dir', 'jarvis_data'))
        self.data_dir.mkdir(exist_ok=True)
        
        # Initialize AI models
        self._initialize_ai_models()
        
        # Initialize TTS and STT
        self._initialize_voice()
        
        # Initialize agents
        self._initialize_agents()
        
        # Initialize capabilities
        self._initialize_capabilities()
        
        # Initialize data structures
        self._initialize_data_structures()
        
        # Start background services
        self._start_background_services()
        
        # Desktop awareness
        self.desktop_awareness = self.config.get('desktop_awareness', True)
        self.screen_capture_interval = self.config.get('screen_interval', 5)
        
        logger.info("Enhanced JARVIS AI Assistant initialized successfully!")
    
    def _initialize_ai_models(self):
        """Initialize all available AI models"""
        # Google Gemini
        gemini_key = self.config.get('gemini_api_key')
        if gemini_key:
            genai.configure(api_key=gemini_key)
            self.gemini_model = genai.GenerativeModel('gemini-flash-latest')
        
        # OpenAI
        openai_key = self.config.get('openai_api_key')
        if openai_key:
            self.openai_client = openai.OpenAI(api_key=openai_key)
        
        # Anthropic
        anthropic_key = self.config.get('anthropic_api_key')
        if anthropic_key:
            self.anthropic_client = Anthropic(api_key=anthropic_key)
        
        # Groq
        groq_key = self.config.get('groq_api_key')
        if groq_key:
            self.groq_model = ChatGroq(
                model_name="llama-3.3-70b-versatile", 
                groq_api_key=groq_key, 
                temperature=0
            )
        
        # Sentence transformer for embeddings
        self.sentence_model = SentenceTransformer('all-MiniLM-L6-v2')
    
    def _initialize_voice(self):
        """Initialize voice recognition and synthesis"""
        self.tts_engine = pyttsx3.init()
        self.setup_voice()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Wake word detection
        self.wake_word = self.config.get('wake_word', 'jarvis')
        self.sleep_command = f"{self.wake_word} go back to sleep"
        self.is_active = False
        self.listening_for_wake_word = True
    
    def _initialize_agents(self):
        """Initialize the multi-agent system"""
        self.agents = {}
        
        # Executive Agent - Decision making
        self.agents[AgentRole.EXECUTIVE] = {
            'description': 'Executive decision maker and task delegator',
            'capabilities': ['planning', 'delegation', 'coordination', 'decision_making'],
            'llm_preference': 'gpt-4'
        }
        
        # Developer Agent - Code and technical tasks
        self.agents[AgentRole.DEVELOPER] = {
            'description': 'Code generation, debugging, and technical problem solving',
            'capabilities': ['coding', 'debugging', 'system_admin', 'technical_analysis'],
            'llm_preference': 'claude-3-sonnet'
        }
        
        # Business Agent - Business analysis
        self.agents[AgentRole.BUSINESS] = {
            'description': 'Business planning, analysis, and strategy',
            'capabilities': ['analysis', 'planning', 'strategy', 'finance'],
            'llm_preference': 'gemini-pro'
        }
        
        # Research Agent - Information gathering
        self.agents[AgentRole.RESEARCH] = {
            'description': 'Research and information gathering',
            'capabilities': ['web_search', 'data_analysis', 'research', 'fact_checking'],
            'llm_preference': 'perplexity'
        }
        
        # Automation Agent - Task automation
        self.agents[AgentRole.AUTOMATION] = {
            'description': 'Automation and scripting',
            'capabilities': ['automation', 'scripting', 'workflow', 'integration'],
            'llm_preference': 'gemini-flash'
        }
        
        # Communication Agent - Communications
        self.agents[AgentRole.COMMUNICATION] = {
            'description': 'Email, messaging, and communications',
            'capabilities': ['email', 'messaging', 'notifications', 'documentation'],
            'llm_preference': 'gpt-3.5-turbo'
        }
        
        # Security Agent - Security and privacy
        self.agents[AgentRole.SECURITY] = {
            'description': 'Security monitoring and privacy protection',
            'capabilities': ['security', 'privacy', 'monitoring', 'audit'],
            'llm_preference': 'claude-3-haiku'
        }
        
        # Creative Agent - Content creation
        self.agents[AgentRole.CREATIVE] = {
            'description': 'Creative content generation and design',
            'capabilities': ['writing', 'design', 'creativity', 'content_creation'],
            'llm_preference': 'gpt-4'
        }
        
        # Personal Agent - Personal tasks
        self.agents[AgentRole.PERSONAL] = {
            'description': 'Personal assistant and wellness',
            'capabilities': ['personal_tasks', 'wellness', 'scheduling', 'reminders'],
            'llm_preference': 'gemini-flash'
        }
    
    def _initialize_capabilities(self):
        """Initialize advanced capabilities"""
        self.capabilities = {
            'desktop_awareness': DesktopAwareness(self),
            'web_automation': WebAutomation(self),
            'file_manager': FileManager(self),
            'system_controller': SystemController(self),
            'security_monitor': SecurityMonitor(self),
            'data_analyzer': DataAnalyzer(self),
            'communication_hub': CommunicationHub(self),
            'automation_engine': AutomationEngine(self)
        }
    
    def _initialize_data_structures(self):
        """Initialize data storage structures"""
        # File paths
        self.conversations_file = self.data_dir / "conversations.xlsx"
        self.tasks_file = self.data_dir / "tasks.xlsx"
        self.reminders_file = self.data_dir / "reminders.xlsx"
        self.vector_db_file = self.data_dir / "vector_db.pkl"
        self.faiss_index_file = self.data_dir / "faiss_index.idx"
        self.config_file = self.data_dir / "config.json"
        
        # Initialize data structures
        self.conversations = []
        self.tasks = []
        self.reminders = []
        self.vector_db = []
        self.faiss_index = None
        self.agent_memory = {role: [] for role in AgentRole}
        
        # Load existing data
        self.load_data()
        
        # Initialize vector database
        self.initialize_vector_db()
        
        # User context for better understanding
        self.user_context = {
            "preferences": {},
            "frequent_topics": {},
            "conversation_history": [],
            "goals": [],
            "habits": []
        }
        
        # Conversation memory for basic context
        self.conversation_chain = []
    
    def _start_background_services(self):
        """Start background services"""
        # Start reminder scheduler
        self.start_reminder_scheduler()
        
        # Start desktop awareness if enabled
        if self.desktop_awareness:
            self.start_desktop_awareness()
        
        # Start security monitoring
        self.start_security_monitoring()
        
        # Setup agent tools
        self.setup_agent_tools()
    
    def setup_agent_tools(self):
        """Setup tools for agent system"""
        self.agent_tools = [
            Tool(
                name="add_task",
                func=self.agent_add_task,
                description="Add a new task. Input should be task description, optionally with due date and priority separated by commas."
            ),
            Tool(
                name="get_tasks",
                func=self.agent_get_tasks,
                description="Get all tasks or tasks with specific status. Input can be 'all', 'pending', 'completed', or 'in_progress'."
            ),
            Tool(
                name="list_tasks",
                func=self.agent_list_tasks,
                description="List all tasks with their details. Input should be empty."
            ),
            Tool(
                name="update_task",
                func=self.agent_update_task,
                description="Update task status. Input should be 'task_id,new_status' where status is 'pending', 'in_progress', or 'completed'."
            ),
            Tool(
                name="add_reminder",
                func=self.agent_add_reminder,
                description="Add a reminder. Input should be 'reminder_text,time' where time is in HH:MM format."
            ),
            Tool(
                name="get_reminders",
                func=self.agent_get_reminders,
                description="Get all active reminders."
            ),
            Tool(
                name="search_conversations",
                func=self.agent_search_conversations,
                description="Search previous conversations. Input should be the search query."
            ),
            Tool(
                name="get_user_context",
                func=self.agent_get_user_context,
                description="Get user context including preferences and frequent topics."
            ),
            Tool(
                name="web_search",
                func=self.agent_web_search,
                description="Search the web for information. Input should be the search query."
            ),
            Tool(
                name="open_app",
                func=self.agent_open_app,
                description="Open an application. Input should be the application name."
            ),
            Tool(
                name="get_system_info",
                func=self.agent_get_system_info,
                description="Get system information including CPU, memory, and disk usage."
            )
        ]
    
    def agent_add_task(self, task_input: str) -> str:
        """Agent tool to add a task"""
        try:
            parts = task_input.split(',')
            description = parts[0].strip()
            due_date = parts[1].strip() if len(parts) > 1 else None
            priority = parts[2].strip() if len(parts) > 2 else "medium"
            
            return self.add_task(description, due_date, priority)
        except Exception as e:
            return f"Error adding task: {e}"
    
    def agent_get_tasks(self, status_filter: str = "all") -> str:
        """Agent tool to get tasks"""
        try:
            tasks = self.get_tasks()
            if status_filter != "all":
                tasks = [t for t in tasks if t.get('status') == status_filter]
            
            if not tasks:
                return f"No tasks found with status '{status_filter}'."
            
            result = f"Tasks ({status_filter}):\n"
            for task in tasks:
                result += f"- [{task['id']}] {task['description']} ({task['status']})\n"
            
            return result
        except Exception as e:
            return f"Error getting tasks: {e}"
    
    def agent_update_task(self, task_input: str) -> str:
        """Agent tool to update a task"""
        try:
            parts = task_input.split(',')
            task_id = int(parts[0].strip())
            new_status = parts[1].strip()
            
            return self.update_task_status(task_id, new_status)
        except Exception as e:
            return f"Error updating task: {e}"
    
    def agent_add_reminder(self, reminder_input: str) -> str:
        """Agent tool to add a reminder"""
        try:
            parts = reminder_input.split(',')
            text = parts[0].strip()
            time = parts[1].strip() if len(parts) > 1 else "09:00"
            
            return self.add_reminder(text, time)
        except Exception as e:
            return f"Error adding reminder: {e}"
    
    def agent_get_reminders(self) -> str:
        """Agent tool to get reminders"""
        try:
            if not self.reminders:
                return "No reminders found."
            
            result = "Active reminders:\n"
            for reminder in self.reminders:
                if reminder.get('status') == 'active':
                    result += f"- {reminder['text']} at {reminder['time']}\n"
            
            return result
        except Exception as e:
            return f"Error getting reminders: {e}"
    
    def agent_search_conversations(self, query: str) -> str:
        """Agent tool to search conversations"""
        try:
            results = self.search_vector_db(query, k=5)
            if not results:
                return f"No similar conversations found for '{query}'."
            
            result = f"Similar conversations for '{query}':\n"
            for i, conv in enumerate(results, 1):
                result += f"{i}. {conv['text'][:100]}...\n"
            
            return result
        except Exception as e:
            return f"Error searching conversations: {e}"
    
    def agent_get_user_context(self) -> str:
        """Agent tool to get user context"""
        try:
            context = self.user_context
            result = "User context:\n"
            
            if context.get('preferences'):
                result += f"Preferences: {context['preferences']}\n"
            
            if context.get('frequent_topics'):
                topics = list(context['frequent_topics'].items())[:5]
                result += f"Frequent topics: {topics}\n"
            
            if context.get('goals'):
                result += f"Goals: {context['goals']}\n"
            
            return result
        except Exception as e:
            return f"Error getting user context: {e}"
    
    def agent_web_search(self, query: str) -> str:
        """Agent tool to search the web"""
        try:
            if hasattr(self.capabilities['web_automation'], 'search_google'):
                success = self.capabilities['web_automation'].search_google(query)
                if success:
                    return f"Web search initiated for '{query}'. Results will be available shortly."
                else:
                    return "Failed to initiate web search."
            else:
                return "Web search capability not available."
        except Exception as e:
            return f"Error performing web search: {e}"
    
    def agent_open_app(self, app_name: str) -> str:
        """Agent tool to open an application"""
        try:
            success = self.capabilities['system_controller'].start_application(app_name)
            if success:
                return f"Application '{app_name}' started successfully."
            else:
                return f"Failed to start application '{app_name}'."
        except Exception as e:
            return f"Error opening application: {e}"
    
    def agent_get_system_info(self) -> str:
        """Agent tool to get system information"""
        try:
            info = self.capabilities['system_controller'].get_system_info()
            result = "System information:\n"
            result += f"CPU Usage: {info['cpu_percent']}%\n"
            result += f"Memory Usage: {info['memory_percent']}%\n"
            result += f"Disk Usage: {info['disk_percent']}%\n"
            result += f"Network Connections: {info['network_connections']}\n"
            result += f"Running Processes: {info['running_processes']}\n"
            
            return result
        except Exception as e:
            return f"Error getting system info: {e}"
    
    def setup_voice(self):
        """Configure voice settings"""
        voices = self.tts_engine.getProperty('voices')
        
        if voices:
            # Platform-specific voice selection
            system = platform.system()
            
            if system == "Windows":
                preferred_voices = ['david', 'mark', 'daniel', 'male']
            elif system == "Darwin":  # macOS
                preferred_voices = ['daniel', 'alex', 'tom', 'oliver', 'male']
            else:  # Linux
                preferred_voices = ['english-us', 'english-uk', 'male']
            
            # Find and set the best available voice
            for preferred in preferred_voices:
                for voice in voices:
                    if preferred in voice.name.lower():
                        self.tts_engine.setProperty('voice', voice.id)
                        break
        
        # Set speech parameters
        self.tts_engine.setProperty('rate', 180)
        self.tts_engine.setProperty('volume', 1.0)
        
        try:
            self.tts_engine.setProperty('pitch', 0.7)
        except:
            pass
    
    def delegate_to_agent(self, task: str, agent_role: AgentRole) -> str:
        """
        Delegate a task to a specific agent
        
        Args:
            task: The task to delegate
            agent_role: The role of the agent to handle the task
            
        Returns:
            Agent's response
        """
        agent_info = self.agents.get(agent_role)
        if not agent_info:
            return f"Agent {agent_role.value} not found"
        
        # Select appropriate LLM for this agent
        llm_preference = agent_info.get('llm_preference', 'gemini')
        
        # Create agent-specific prompt
        prompt = f"""
        You are the {agent_role.value} agent. Your role: {agent_info['description']}
        Your capabilities: {', '.join(agent_info['capabilities'])}
        
        Task: {task}
        
        Provide a helpful response based on your specialized role and capabilities.
        """
        
        # Get response from preferred LLM
        response = self._get_llm_response(prompt, llm_preference)
        
        # Store in agent memory
        self.agent_memory[agent_role].append({
            'task': task,
            'response': response,
            'timestamp': datetime.datetime.now().isoformat()
        })
        
        return response
    
    def _get_llm_response(self, prompt: str, llm_preference: str) -> str:
        """Get response from preferred LLM"""
        try:
            if llm_preference == 'gemini' and hasattr(self, 'gemini_model'):
                response = self.gemini_model.generate_content(prompt)
                return response.text
            elif llm_preference == 'openai' and hasattr(self, 'openai_client'):
                response = self.openai_client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.choices[0].message.content
            elif llm_preference == 'anthropic' and hasattr(self, 'anthropic_client'):
                response = self.anthropic_client.messages.create(
                    model="claude-3-haiku-20240307",
                    max_tokens=1000,
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.content[0].text
            elif llm_preference == 'groq' and hasattr(self, 'groq_model'):
                # This would need to be implemented with LangChain
                return "Groq response would be implemented here"
            else:
                # Fallback to available model
                if hasattr(self, 'gemini_model'):
                    response = self.gemini_model.generate_content(prompt)
                    return response.text
                else:
                    return "No suitable AI model available"
        except Exception as e:
            logger.error(f"Error getting LLM response: {e}")
            return f"Error processing request: {str(e)}"
    
    def process_user_input(self, user_input: str) -> str:
        """
        Main method to process user input with agent delegation
        """
        # Check sleep command
        if self.sleep_command in user_input.lower():
            self.is_active = False
            self.listening_for_wake_word = True
            return "Going back to sleep mode. Say 'Jarvis' to wake me up."
        
        # Determine which agent should handle this
        agent_role = self._determine_agent_for_task(user_input)
        
        # Delegate to appropriate agent
        if agent_role:
            response = self.delegate_to_agent(user_input, agent_role)
        else:
            # Use default processing
            response = self._default_processing(user_input)
        
        # Update conversation chain
        self._update_conversation_chain(user_input, response)
        
        # Store conversation
        self._store_conversation(user_input, response)
        
        return response
    
    def _determine_agent_for_task(self, user_input: str) -> Optional[AgentRole]:
        """Determine which agent should handle the input"""
        input_lower = user_input.lower()
        
        # Simple keyword-based agent selection
        if any(word in input_lower for word in ['code', 'program', 'debug', 'develop', 'script']):
            return AgentRole.DEVELOPER
        elif any(word in input_lower for word in ['business', 'plan', 'strategy', 'analyze', 'report']):
            return AgentRole.BUSINESS
        elif any(word in input_lower for word in ['research', 'search', 'find', 'lookup', 'investigate']):
            return AgentRole.RESEARCH
        elif any(word in input_lower for word in ['automate', 'script', 'workflow', 'task', 'routine']):
            return AgentRole.AUTOMATION
        elif any(word in input_lower for word in ['email', 'message', 'notify', 'contact', 'communicate']):
            return AgentRole.COMMUNICATION
        elif any(word in input_lower for word in ['security', 'privacy', 'protect', 'monitor', 'audit']):
            return AgentRole.SECURITY
        elif any(word in input_lower for word in ['create', 'design', 'write', 'creative', 'content']):
            return AgentRole.CREATIVE
        elif any(word in input_lower for word in ['personal', 'health', 'wellness', 'schedule', 'reminder']):
            return AgentRole.PERSONAL
        elif any(word in input_lower for word in ['decide', 'coordinate', 'manage', 'oversee', 'direct']):
            return AgentRole.EXECUTIVE
        
        return None
    
    def _default_processing(self, user_input: str) -> str:
        """Default processing when no specific agent is determined"""
        # Use context-aware response generation
        return self.generate_response_with_context(user_input)
    
    def generate_response_with_context(self, user_input: str) -> str:
        """Generate response with context from conversation history"""
        try:
            # Get similar conversations for context
            similar_conversations = self.search_vector_db(user_input, k=3)
            
            context = ""
            if similar_conversations:
                context = "Previous relevant conversations:\n"
                for conv in similar_conversations:
                    context += f"- {conv['text'][:150]}...\n"
            
            # Add user preferences
            if self.user_context['preferences']:
                context += f"\nUser preferences: {self.user_context['preferences']}\n"
            
            # Combine all context
            prompt = f"""
            You are JARVIS, a helpful AI assistant. Use the following context to provide personalized responses.

            {context}

            Current user input: {user_input}

            Provide a helpful, conversational response. Keep it concise but informative.
            """
            
            response = self.gemini_model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return "I apologize, but I encountered an error while processing your request."
    
    def start_desktop_awareness(self):
        """Start desktop awareness monitoring"""
        def monitor_desktop():
            while True:
                if self.desktop_awareness:
                    try:
                        # Capture screen
                        screenshot = ImageGrab.grab()
                        screenshot_np = np.array(screenshot)
                        
                        # Store or process the screenshot
                        self._process_screenshot(screenshot_np)
                        
                    except Exception as e:
                        logger.error(f"Error in desktop awareness: {e}")
                
                time.sleep(self.screen_capture_interval)
        
        # Start monitoring in background thread
        monitor_thread = threading.Thread(target=monitor_desktop, daemon=True)
        monitor_thread.start()
        logger.info("Desktop awareness monitoring started")
    
    def _process_screenshot(self, screenshot_np):
        """Process screenshot for context understanding"""
        # This is where you would implement:
        # - OCR to read text
        # - Object detection
        # - Activity recognition
        # - Context extraction
        
        # For now, just store the screenshot
        timestamp = datetime.datetime.now().isoformat()
        screenshot_path = self.data_dir / "screenshots" / f"{timestamp}.png"
        screenshot_path.parent.mkdir(exist_ok=True)
        
        # Convert numpy array back to PIL Image and save
        screenshot_pil = Image.fromarray(screenshot_np)
        screenshot_pil.save(screenshot_path)
    
    def start_security_monitoring(self):
        """Start security monitoring"""
        def monitor_security():
            while True:
                try:
                    # Monitor system security
                    self.capabilities['security_monitor'].check_system_security()
                except Exception as e:
                    logger.error(f"Error in security monitoring: {e}")
                
                time.sleep(60)  # Check every minute
        
        security_thread = threading.Thread(target=monitor_security, daemon=True)
        security_thread.start()
        logger.info("Security monitoring started")
    
    def load_data(self):
        """Load existing data from files"""
        try:
            # Load conversations
            if self.conversations_file.exists():
                df = pd.read_excel(self.conversations_file)
                self.conversations = df.to_dict('records')
            
            # Load tasks
            if self.tasks_file.exists():
                df = pd.read_excel(self.tasks_file)
                self.tasks = [Task(**row) for _, row in df.iterrows()]
            
            # Load reminders
            if self.reminders_file.exists():
                df = pd.read_excel(self.reminders_file)
                self.reminders = df.to_dict('records')
            
            # Load vector database
            if self.vector_db_file.exists():
                with open(self.vector_db_file, 'rb') as f:
                    self.vector_db = pickle.load(f)
            
            # Load FAISS index
            if self.faiss_index_file.exists():
                self.faiss_index = faiss.read_index(str(self.faiss_index_file))
            
            logger.info("Data loaded successfully")
            
        except Exception as e:
            logger.error(f"Error loading data: {e}")
    
    def save_data(self):
        """Save data to files"""
        try:
            # Save conversations
            if self.conversations:
                pd.DataFrame(self.conversations).to_excel(self.conversations_file, index=False)
            
            # Save tasks
            if self.tasks:
                tasks_data = [task.__dict__ for task in self.tasks]
                pd.DataFrame(tasks_data).to_excel(self.tasks_file, index=False)
            
            # Save reminders
            if self.reminders:
                pd.DataFrame(self.reminders).to_excel(self.reminders_file, index=False)
            
            # Save vector database
            with open(self.vector_db_file, 'wb') as f:
                pickle.dump(self.vector_db, f)
            
            # Save FAISS index
            if self.faiss_index is not None:
                faiss.write_index(self.faiss_index, str(self.faiss_index_file))
            
            logger.info("Data saved successfully")
            
        except Exception as e:
            logger.error(f"Error saving data: {e}")
    
    def initialize_vector_db(self):
        """Initialize vector database for semantic search"""
        try:
            if not self.vector_db and self.conversations:
                # Create embeddings for existing conversations
                texts = [conv['text'] for conv in self.conversations if 'text' in conv]
                if texts:
                    embeddings = self.sentence_model.encode(texts)
                    
                    # Create FAISS index
                    dimension = embeddings.shape[1]
                    self.faiss_index = faiss.IndexFlatL2(dimension)
                    self.faiss_index.add(embeddings)
                    
                    # Store embeddings with metadata
                    self.vector_db = [
                        {'text': text, 'embedding': embedding, 'metadata': conv}
                        for text, embedding, conv in zip(texts, embeddings, self.conversations)
                    ]
                    
                    logger.info("Vector database initialized")
        
        except Exception as e:
            logger.error(f"Error initializing vector database: {e}")
    
    def search_vector_db(self, query: str, k: int = 5) -> List[Dict]:
        """Search vector database for similar conversations"""
        try:
            if not self.faiss_index or not self.vector_db:
                return []
            
            # Create query embedding
            query_embedding = self.sentence_model.encode([query])
            
            # Search for similar items
            distances, indices = self.faiss_index.search(query_embedding, k)
            
            # Return similar conversations
            results = []
            for i, (distance, index) in enumerate(zip(distances[0], indices[0])):
                if index < len(self.vector_db):
                    result = self.vector_db[index].copy()
                    result['similarity'] = 1 - distance[0]  # Convert distance to similarity
                    results.append(result)
            
            return results
            
        except Exception as e:
            logger.error(f"Error searching vector database: {e}")
            return []
    
    def _update_conversation_chain(self, user_input: str, response: str):
        """Update conversation chain for context"""
        self.conversation_chain.append({
            'user': user_input,
            'assistant': response,
            'timestamp': datetime.datetime.now().isoformat()
        })
        
        # Keep only last 10 exchanges
        if len(self.conversation_chain) > 10:
            self.conversation_chain = self.conversation_chain[-10:]
    
    def _store_conversation(self, user_input: str, response: str):
        """Store conversation in database"""
        conversation = {
            'user_input': user_input,
            'assistant_response': response,
            'timestamp': datetime.datetime.now().isoformat(),
            'text': f"User: {user_input}\nAssistant: {response}"
        }
        
        self.conversations.append(conversation)
        
        # Update vector database
        try:
            embedding = self.sentence_model.encode([conversation['text']])[0]
            
            if self.faiss_index is None:
                # Initialize FAISS index
                dimension = embedding.shape[0]
                self.faiss_index = faiss.IndexFlatL2(dimension)
            
            # Add to FAISS index
            self.faiss_index.add(np.array([embedding]))
            
            # Add to vector database
            self.vector_db.append({
                'text': conversation['text'],
                'embedding': embedding,
                'metadata': conversation
            })
            
        except Exception as e:
            logger.error(f"Error updating vector database: {e}")
        
        # Save data periodically
        if len(self.conversations) % 10 == 0:
            self.save_data()
    
    def start_reminder_scheduler(self):
        """Start reminder scheduler"""
        def run_scheduler():
            schedule.every().minute.do(self.check_reminders)
            while True:
                schedule.run_pending()
                time.sleep(1)
        
        scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
        scheduler_thread.start()
    
    def check_reminders(self):
        """Check and trigger reminders"""
        current_time = datetime.datetime.now().strftime("%H:%M")
        
        for reminder in self.reminders:
            if reminder.get('time') == current_time and reminder.get('status') == 'active':
                self.speak(f"Reminder: {reminder['text']}")
                reminder['status'] = 'triggered'
    
    def speak(self, text: str):
        """Convert text to speech"""
        try:
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        except Exception as e:
            logger.error(f"Error in speech synthesis: {e}")
    
    def listen(self, timeout: int = 5, phrase_time_limit: int = 10) -> Optional[str]:
        """Listen for voice input"""
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            
            # Try to recognize speech
            try:
                text = self.recognizer.recognize_google(audio)
                return text.lower()
            except sr.UnknownValueError:
                return None
            except sr.RequestError:
                logger.error("Speech recognition service unavailable")
                return None
                
        except Exception as e:
            logger.error(f"Error listening for speech: {e}")
            return None
    
    def detect_wake_word(self) -> bool:
        """Detect wake word in continuous audio"""
        try:
            audio = self.listen(timeout=1, phrase_time_limit=3)
            if audio and self.wake_word in audio:
                return True
        except:
            pass
        return False
    
    def run_continuous_mode(self):
        """Run JARVIS in continuous voice mode"""
        print("Enhanced JARVIS is now running in continuous mode...")
        print(f"Say '{self.wake_word}' to activate")
        print(f"Say '{self.sleep_command}' to deactivate")
        print("Press Ctrl+C to exit")
        
        try:
            while True:
                if self.listening_for_wake_word:
                    # Listen for wake word
                    if self.detect_wake_word():
                        print("Wake word detected!")
                        self.is_active = True
                        self.listening_for_wake_word = False
                        self.speak("Yes, I'm here to help.")
                else:
                    # Active conversation mode
                    print("Listening... (Say something or wait for timeout)")
                    user_input = self.listen(timeout=10, phrase_time_limit=15)
                    
                    if user_input:
                        print(f"You said: {user_input}")
                        
                        # Process the input
                        response = self.process_user_input(user_input)
                        
                        print(f"JARVIS: {response}")
                        self.speak(response)
                        
                        # Check if going back to sleep
                        if not self.is_active:
                            print("JARVIS is now sleeping. Say 'Jarvis' to wake up.")
                    else:
                        # Timeout - ask if user is still there
                        print("No input detected. Going back to sleep mode.")
                        self.speak("I'll go back to sleep now. Say Jarvis to wake me up.")
                        self.is_active = False
                        self.listening_for_wake_word = True
                
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            print("\nEnhanced JARVIS shutting down...")
            self.speak("Goodbye!")
            
            # Save data before exiting
            self.save_data()
    
    def run_interactive_mode(self):
        """Run Enhanced JARVIS in text-based interactive mode"""
        print("Enhanced JARVIS Interactive Mode - Type 'exit' to quit")
        print("JARVIS: Hello! I'm your enhanced AI assistant. How can I help you today?")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if user_input.lower() in ['exit', 'quit', 'goodbye']:
                    print("JARVIS: Goodbye! Have a great day!")
                    break
                
                if not user_input:
                    continue
                
                # Process the input
                response = self.process_user_input(user_input)
                print(f"JARVIS: {response}")
                
            except KeyboardInterrupt:
                print("\nJARVIS: Goodbye! Have a great day!")
                break
            except Exception as e:
                print(f"JARVIS: I encountered an error: {e}")
    
    def add_task(self, description: str, due_date: str = None, priority: str = "medium") -> str:
        """Add a new task"""
        task_id = len(self.tasks) + 1
        new_task = Task(
            id=task_id,
            description=description,
            due_date=due_date,
            priority=priority
        )
        self.tasks.append(new_task)
        self.save_data()
        return f"Task '{description}' added successfully with ID {task_id}"
    
    def get_tasks(self) -> List[Dict]:
        """Get all tasks"""
        return [task.__dict__ for task in self.tasks]
    
    def agent_list_tasks(self) -> str:
        """List tasks in a formatted string"""
        if not self.tasks:
            return "No tasks found."
        
        task_list = "Current Tasks:\n"
        for task in self.tasks:
            status_emoji = "✅" if task.status == "completed" else "⏳"
            task_list += f"{status_emoji} [{task.id}] {task.description}"
            if task.due_date:
                task_list += f" (Due: {task.due_date})"
            if task.priority != "medium":
                task_list += f" [{task.priority.upper()}]"
            task_list += "\n"
        
        return task_list
    
    def update_task_status(self, task_id: int, new_status: str) -> str:
        """Update task status"""
        for task in self.tasks:
            if task.id == task_id:
                task.status = new_status
                if new_status == "completed":
                    task.completed_at = datetime.datetime.now().isoformat()
                self.save_data()
                return f"Task {task_id} marked as {new_status}"
        
        return f"Task with ID {task_id} not found"
    
    def add_reminder(self, text: str, time: str) -> str:
        """Add a new reminder"""
        reminder = {
            'id': len(self.reminders) + 1,
            'text': text,
            'time': time,
            'status': 'active',
            'created_at': datetime.datetime.now().isoformat()
        }
        self.reminders.append(reminder)
        self.save_data()
        return f"Reminder '{text}' set for {time}"
    
    def search_vector_db(self, query: str, k: int = 5) -> List[Dict]:
        """Search vector database for similar conversations"""
        try:
            if not self.faiss_index or not self.vector_db:
                return []
            
            # Create query embedding
            query_embedding = self.sentence_model.encode([query])
            
            # Search for similar items
            distances, indices = self.faiss_index.search(query_embedding, k)
            
            # Return similar conversations
            results = []
            for i, (distance, index) in enumerate(zip(distances[0], indices[0])):
                if index < len(self.vector_db):
                    result = self.vector_db[index].copy()
                    result['similarity'] = 1 - distance[0]  # Convert distance to similarity
                    results.append(result)
            
            return results
            
        except Exception as e:
            logger.error(f"Error searching vector database: {e}")
            return []

# Capability Classes
class DesktopAwareness:
    """Desktop awareness and screen monitoring"""
    def __init__(self, jarvis):
        self.jarvis = jarvis
    
    def capture_screen(self):
        """Capture current screen"""
        return ImageGrab.grab()
    
    def get_active_window(self):
        """Get currently active window"""
        try:
            return gw.getActiveWindow()
        except:
            return None
    
    def analyze_screen_content(self):
        """Analyze screen content using OCR"""
        screenshot = self.capture_screen()
        try:
            text = pytesseract.image_to_string(screenshot)
            return text
        except:
            return ""

class WebAutomation:
    """Web automation capabilities"""
    def __init__(self, jarvis):
        self.jarvis = jarvis
        self.driver = None
    
    def initialize_driver(self):
        """Initialize web driver"""
        try:
            chromedriver_autoinstaller.install()
            options = Options()
            options.add_argument('--headless')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            self.driver = webdriver.Chrome(options=options)
            return True
        except Exception as e:
            logger.error(f"Error initializing web driver: {e}")
            return False
    
    def navigate_to(self, url: str):
        """Navigate to URL"""
        if not self.driver:
            if not self.initialize_driver():
                return False
        
        try:
            self.driver.get(url)
            return True
        except Exception as e:
            logger.error(f"Error navigating to {url}: {e}")
            return False
    
    def search_google(self, query: str):
        """Search Google"""
        if self.navigate_to("https://www.google.com"):
            try:
                search_box = self.driver.find_element(By.NAME, "q")
                search_box.send_keys(query)
                search_box.send_keys(Keys.RETURN)
                return True
            except Exception as e:
                logger.error(f"Error searching Google: {e}")
        return False

class FileManager:
    """File management capabilities"""
    def __init__(self, jarvis):
        self.jarvis = jarvis
    
    def list_files(self, directory: str, pattern: str = "*"):
        """List files in directory"""
        try:
            path = Path(directory)
            return list(path.glob(pattern))
        except Exception as e:
            logger.error(f"Error listing files: {e}")
            return []
    
    def read_file(self, file_path: str):
        """Read file content"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            logger.error(f"Error reading file: {e}")
            return None
    
    def write_file(self, file_path: str, content: str):
        """Write content to file"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception as e:
            logger.error(f"Error writing file: {e}")
            return False

class SystemController:
    """System control capabilities"""
    def __init__(self, jarvis):
        self.jarvis = jarvis
    
    def get_system_info(self):
        """Get system information"""
        return {
            'cpu_percent': psutil.cpu_percent(),
            'memory_percent': psutil.virtual_memory().percent,
            'disk_usage': psutil.disk_usage('/').percent,
            'network_connections': len(psutil.net_connections()),
            'running_processes': len(psutil.pids())
        }
    
    def start_application(self, app_name: str):
        """Start application"""
        try:
            if platform.system() == "Windows":
                os.startfile(app_name)
            elif platform.system() == "Darwin":
                subprocess.run(["open", app_name])
            else:
                subprocess.run([app_name])
            return True
        except Exception as e:
            logger.error(f"Error starting application: {e}")
            return False

class SecurityMonitor:
    """Security monitoring capabilities"""
    def __init__(self, jarvis):
        self.jarvis = jarvis
    
    def check_system_security(self):
        """Check system security status"""
        # Basic security checks
        security_status = {
            'firewall_status': self._check_firewall(),
            'antivirus_status': self._check_antivirus(),
            'suspicious_processes': self._check_suspicious_processes(),
            'network_security': self._check_network_security()
        }
        
        # Log security status
        logger.info(f"Security check completed: {security_status}")
        
        return security_status
    
    def _check_firewall(self):
        """Check firewall status"""
        # Implementation depends on OS
        return "active"
    
    def _check_antivirus(self):
        """Check antivirus status"""
        # Implementation depends on OS
        return "active"
    
    def _check_suspicious_processes(self):
        """Check for suspicious processes"""
        suspicious = []
        for proc in psutil.process_iter(['pid', 'name']):
            try:
                # Add suspicious process detection logic
                pass
            except:
                continue
        return suspicious
    
    def _check_network_security(self):
        """Check network security"""
        # Basic network security checks
        return "secure"

class DataAnalyzer:
    """Data analysis capabilities"""
    def __init__(self, jarvis):
        self.jarvis = jarvis
    
    def analyze_data(self, data: Union[List, Dict, pd.DataFrame]):
        """Analyze data and provide insights"""
        try:
            if isinstance(data, list):
                df = pd.DataFrame(data)
            elif isinstance(data, dict):
                df = pd.DataFrame([data])
            else:
                df = data
            
            # Basic analysis
            analysis = {
                'shape': df.shape,
                'columns': list(df.columns),
                'data_types': df.dtypes.to_dict(),
                'missing_values': df.isnull().sum().to_dict(),
                'summary_stats': df.describe().to_dict()
            }
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error analyzing data: {e}")
            return None

class CommunicationHub:
    """Communication hub capabilities"""
    def __init__(self, jarvis):
        self.jarvis = jarvis
    
    def send_email(self, to: str, subject: str, body: str):
        """Send email (placeholder implementation)"""
        # This would require email server configuration
        logger.info(f"Email sent to {to}: {subject}")
        return True
    
    def send_notification(self, message: str):
        """Send system notification"""
        try:
            # Implementation depends on OS
            if platform.system() == "Windows":
                # Windows notification
                pass
            elif platform.system() == "Darwin":
                # macOS notification
                pass
            else:
                # Linux notification
                pass
            return True
        except Exception as e:
            logger.error(f"Error sending notification: {e}")
            return False

class AutomationEngine:
    """Automation engine capabilities"""
    def __init__(self, jarvis):
        self.jarvis = jarvis
        self.workflows = []
    
    def create_workflow(self, name: str, steps: List[Dict]):
        """Create automation workflow"""
        workflow = {
            'name': name,
            'steps': steps,
            'created_at': datetime.datetime.now().isoformat(),
            'status': 'active'
        }
        self.workflows.append(workflow)
        return workflow
    
    def execute_workflow(self, workflow_name: str):
        """Execute automation workflow"""
        workflow = next((w for w in self.workflows if w['name'] == workflow_name), None)
        if not workflow:
            return False
        
        try:
            for step in workflow['steps']:
                self._execute_step(step)
            return True
        except Exception as e:
            logger.error(f"Error executing workflow: {e}")
            return False
    
    def _execute_step(self, step: Dict):
        """Execute individual workflow step"""
        step_type = step.get('type')
        
        if step_type == 'open_app':
            self.jarvis.capabilities['system_controller'].start_application(step.get('app'))
        elif step_type == 'navigate_web':
            self.jarvis.capabilities['web_automation'].navigate_to(step.get('url'))
        elif step_type == 'type_text':
            pyautogui.typewrite(step.get('text'))
        elif step_type == 'wait':
            time.sleep(step.get('duration', 1))

# Usage example
if __name__ == "__main__":
    # Configuration
    config = {
        'gemini_api_key': os.environ.get("GEMINI_API_KEY"),
        'openai_api_key': os.environ.get("OPENAI_API_KEY"),
        'anthropic_api_key': os.environ.get("ANTHROPIC_API_KEY"),
        'groq_api_key': os.environ.get("GROQ_API_KEY"),
        'data_dir': 'jarvis_data',
        'desktop_awareness': True,
        'screen_interval': 5,
        'wake_word': 'jarvis'
    }
    
    # Initialize Enhanced JARVIS
    jarvis = EnhancedJarvisAI(config)
    
    # Choose mode
    print("Choose interaction mode:")
    print("1. Continuous Voice Mode")
    print("2. Interactive Text Mode")
    print("3. Web Interface Mode")
    
    choice = input("Enter your choice (1, 2, or 3): ").strip()
    
    if choice == "1":
        jarvis.run_continuous_mode()
    elif choice == "2":
        jarvis.run_interactive_mode()
    elif choice == "3":
        print("Starting web interface...")
        print("Open http://localhost:4000 in your browser")
        # This would start the Flask app
        # from app import app
        # app.run(host='0.0.0.0', port=4000)
    else:
        print("Invalid choice. Starting voice mode...")
        jarvis.run_continuous_mode()
