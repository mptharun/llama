"""
Llama Weather Chatbot - Tkinter GUI Frontend
Desktop application with Python Tkinter (no unicode/emoji)
"""

import tkinter as tk
from tkinter import ttk, messagebox
import requests
import threading
from datetime import datetime
from typing import Dict

class ChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Llama Weather Chatbot for India")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        self.API_URL = "http://127.0.0.1:5000/api"
        self.primary_color = "#667eea"
        self.bg_color = "#f0f4f8"
        
        self.root.configure(bg=self.bg_color)
        self.is_loading = False
        
        self.create_ui()
        self.check_backend()
        
    def create_ui(self):
        """Create the main UI components"""
        
        # Header
        header_frame = tk.Frame(self.root, bg=self.primary_color, height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame, 
            text="LLAMA WEATHER CHATBOT FOR INDIA",
            font=("Arial", 18, "bold"),
            bg=self.primary_color,
            fg="white"
        )
        title_label.pack(pady=10)
        
        subtitle = tk.Label(
            header_frame,
            text="Advanced AI with Thinking Process",
            font=("Arial", 10),
            bg=self.primary_color,
            fg="white"
        )
        subtitle.pack(pady=5)
        
        # Status bar
        status_frame = tk.Frame(self.root, bg="white", height=30)
        status_frame.pack(fill=tk.X)
        status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(
            status_frame,
            text="Connecting to backend...",
            font=("Arial", 10),
            bg="white",
            fg="#f59e0b"
        )
        self.status_label.pack(side=tk.LEFT, padx=15, pady=5)
        
        # Main content
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Chat display
        chat_frame = tk.Frame(main_frame, bg=self.bg_color)
        chat_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        scrollbar = ttk.Scrollbar(chat_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.chat_display = tk.Text(
            chat_frame,
            wrap=tk.WORD,
            yscrollcommand=scrollbar.set,
            font=("Arial", 10),
            bg="white",
            state=tk.DISABLED,
            padx=10,
            pady=10
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        scrollbar.config(command=self.chat_display.yview)
        
        # Configure tags
        self.chat_display.tag_config("user", foreground="#1e40af", font=("Arial", 10, "bold"))
        self.chat_display.tag_config("user_text", foreground="#1f2937", font=("Arial", 10))
        self.chat_display.tag_config("bot", foreground="#059669", font=("Arial", 10, "bold"))
        self.chat_display.tag_config("bot_text", foreground="#1f2937", font=("Arial", 10))
        self.chat_display.tag_config("system", foreground="#6b7280", font=("Arial", 9, "italic"))
        self.chat_display.tag_config("thinking", foreground="#667eea", font=("Arial", 9))
        self.chat_display.tag_config("error", foreground="#dc2626", font=("Arial", 10))
        
        # Input frame
        input_frame = tk.Frame(main_frame, bg=self.bg_color)
        input_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.message_input = tk.Text(
            input_frame,
            height=3,
            wrap=tk.WORD,
            font=("Arial", 10),
            bg="white",
            relief=tk.SOLID,
            borderwidth=1,
            padx=10,
            pady=8
        )
        self.message_input.pack(fill=tk.X, side=tk.LEFT, expand=True, padx=(0, 10))
        self.message_input.bind("<Control-Return>", lambda e: self.send_message())
        
        # Buttons
        buttons_frame = tk.Frame(input_frame, bg=self.bg_color)
        buttons_frame.pack(fill=tk.Y, side=tk.RIGHT)
        
        send_btn = tk.Button(
            buttons_frame,
            text="SEND\nCtrl+Enter",
            command=self.send_message,
            bg=self.primary_color,
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=15,
            cursor="hand2"
        )
        send_btn.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        clear_btn = tk.Button(
            buttons_frame,
            text="CLEAR",
            command=self.clear_chat,
            bg="#ef4444",
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=15,
            cursor="hand2"
        )
        clear_btn.pack(fill=tk.BOTH, expand=True)
        
        self.add_system_message("Welcome to Llama Weather Chatbot!\nType your message and press Ctrl+Enter to send.")
        
    def check_backend(self):
        """Check if backend is running"""
        try:
            response = requests.get("{}/health".format(self.API_URL), timeout=2)
            if response.status_code == 200:
                data = response.json()
                status = "[OK] Connected - Model: {}".format(data.get('model', 'Unknown'))
                self.update_status(status, "#10b981")
                self.add_system_message("[OK] Backend connected!\nModel: {}".format(data.get('model', 'Unknown')))
            else:
                self.backend_error()
        except:
            self.backend_error()
    
    def backend_error(self):
        """Handle backend not available"""
        self.update_status("[ERROR] Backend not running", "#ef4444")
        self.add_system_message("[ERROR] Backend is not running!\nPlease start: python backend/main.py")
    
    def send_message(self):
        """Send message to backend"""
        message = self.message_input.get("1.0", tk.END).strip()
        
        if not message:
            messagebox.showwarning("Empty Message", "Please type a message!")
            return
        
        if self.is_loading:
            messagebox.showinfo("Loading", "Wait for response...")
            return
        
        self.add_message(message, "user")
        self.message_input.delete("1.0", tk.END)
        self.message_input.focus()
        
        thread = threading.Thread(target=self._send_request, args=(message,))
        thread.daemon = True
        thread.start()
    
    def _send_request(self, message: str):
        """Send request to backend (background thread)"""
        self.is_loading = True
        self.update_status("[...] Waiting for response...", "#f59e0b")
        
        try:
            response = requests.post(
                "{}/chat".format(self.API_URL),
                json={"message": message},
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                self.add_message(data.get("response", "No response"), "assistant")
                
                if data.get("thinking"):
                    self.add_thinking_details(data.get("thinking"))
                
                self.update_status("[OK] Ready", "#10b981")
            else:
                error = response.json().get("error", "Unknown error")
                self.add_message("Error: {}".format(error), "error")
                self.update_status("[!] Error occurred", "#ef4444")
        
        except requests.exceptions.Timeout:
            self.add_message("[ERROR] Request timeout!", "error")
            self.update_status("[ERROR] Timeout", "#ef4444")
        except requests.exceptions.ConnectionError:
            self.add_message("[ERROR] Connection error! Check if backend is running.", "error")
            self.update_status("[ERROR] Connection failed", "#ef4444")
        except Exception as e:
            self.add_message("[ERROR] {}".format(str(e)), "error")
            self.update_status("[ERROR] Failed", "#ef4444")
        finally:
            self.is_loading = False
    
    def add_message(self, text: str, sender: str):
        """Add message to display"""
        self.chat_display.config(state=tk.NORMAL)
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        if sender == "user":
            self.chat_display.insert(tk.END, "You: ", "user")
            self.chat_display.insert(tk.END, text + "\n", "user_text")
            self.chat_display.insert(tk.END, "  {}\n\n".format(timestamp), "system")
        elif sender == "assistant":
            self.chat_display.insert(tk.END, "Bot: ", "bot")
            self.chat_display.insert(tk.END, text + "\n", "bot_text")
            self.chat_display.insert(tk.END, "  {}\n\n".format(timestamp), "system")
        elif sender == "error":
            self.chat_display.insert(tk.END, text + "\n\n", "error")
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def add_thinking_details(self, thinking: Dict):
        """Add thinking process"""
        self.chat_display.config(state=tk.NORMAL)
        
        try:
            conf = "{}%".format(int(thinking.get('confidence', 0) * 100))
            intent_type = thinking.get('intent', {}).get('type', 'Unknown')
            strategy = thinking.get('response_strategy', 'Standard')
            
            self.chat_display.insert(tk.END, "[THINKING PROCESS]\n", "thinking")
            self.chat_display.insert(tk.END, "-" * 40 + "\n", "thinking")
            self.chat_display.insert(tk.END, "Query Type: {}\n".format(intent_type), "thinking")
            self.chat_display.insert(tk.END, "Confidence: {}\n".format(conf), "thinking")
            self.chat_display.insert(tk.END, "Strategy: {}\n".format(strategy), "thinking")
            
            for step in thinking.get('reasoning_chain', []):
                self.chat_display.insert(tk.END, "  - {}\n".format(step), "thinking")
            
            self.chat_display.insert(tk.END, "-" * 40 + "\n\n", "thinking")
        except:
            pass
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def add_system_message(self, text: str):
        """Add system message"""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, text + "\n\n", "system")
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def update_status(self, message: str, color: str):
        """Update status text"""
        self.status_label.config(text=message, fg=color)
        self.root.update_idletasks()
    
    def clear_chat(self):
        """Clear chat"""
        if messagebox.askyesno("Clear Chat", "Clear all messages?"):
            self.chat_display.config(state=tk.NORMAL)
            self.chat_display.delete("1.0", tk.END)
            self.chat_display.config(state=tk.DISABLED)
            self.add_system_message("Chat cleared!")
            
            try:
                requests.post("{}/clear".format(self.API_URL), timeout=2)
            except:
                pass

def main():
    """Main entry point"""
    root = tk.Tk()
    app = ChatbotGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
