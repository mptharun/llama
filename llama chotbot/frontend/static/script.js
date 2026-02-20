// Variables
const API_URL = 'http://127.0.0.1:5000/api';
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const chatHistory = document.getElementById('chatHistory');
const statusText = document.getElementById('statusText');

let modelInfo = {};

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    checkBackendHealth();
    messageInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
});

// Check backend health
async function checkBackendHealth() {
    try {
        const response = await fetch(`${API_URL}/health`);
        if (response.ok) {
            const data = await response.json();
            modelInfo = data;
            updateStatus('Connected to Backend', '#10b981');
            addSystemMessage('Backend connected! Model: ' + data.model);
        } else {
            throw new Error('Backend not responding');
        }
    } catch (error) {
        updateStatus('Backend not running', '#ef4444');
        addSystemMessage('Backend is not running. Start with: python backend/main.py');
    }
}

// Update status
function updateStatus(message, color) {
    statusText.textContent = message;
    statusText.style.color = color;
}

// Send message
async function sendMessage() {
    const message = messageInput.value.trim();
    
    if (!message) {
        alert('Please enter a message!');
        return;
    }
    
    sendBtn.disabled = true;
    messageInput.disabled = true;
    
    addMessage(message, 'user');
    messageInput.value = '';
    
    updateStatus('Waiting for response...', '#f59e0b');
    
    try {
        const response = await fetch(`${API_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message })
        });
        
        if (response.ok) {
            const data = await response.json();
            addMessage(data.response, 'assistant', data.thinking);
            updateStatus('Ready', '#10b981');
        } else {
            const error = await response.json();
            addMessage(`Error: ${error.error || 'Unknown error'}`, 'assistant');
            updateStatus('Error occurred', '#ef4444');
        }
    } catch (error) {
        addMessage('Connection error. Make sure backend is running on port 5000.', 'assistant');
        updateStatus('Connection failed', '#ef4444');
        console.error('Error:', error);
    } finally {
        sendBtn.disabled = false;
        messageInput.disabled = false;
        messageInput.focus();
    }
}

// Add message to chat
function addMessage(text, sender, thinking = null) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}`;
    
    const time = new Date().toLocaleTimeString('en-US', { 
        hour: '2-digit', 
        minute: '2-digit' 
    });
    
    if (sender === 'user') {
        messageDiv.textContent = text;
    } else if (sender === 'assistant') {
        let thinkingHtml = '';
        if (thinking) {
            const confidence = (thinking.confidence * 100).toFixed(0);
            const stepsHtml = thinking.thinking_steps.map(step => `<li>${step}</li>`).join('');
            thinkingHtml = `
                <details class="thinking-details">
                    <summary>Thinking Process (${confidence}% confident)</summary>
                    <div class="thinking-content">
                        <strong>Query Intent:</strong> ${thinking.intent.type}<br>
                        <strong>Strategy:</strong> ${thinking.response_strategy}<br>
                        <strong>Reasoning Chain:</strong>
                        <ol>${thinking.reasoning_chain.map(r => `<li>${r}</li>`).join('')}</ol>
                        <strong>Thinking Steps:</strong>
                        <ul>${stepsHtml}</ul>
                    </div>
                </details>
            `;
        }
        messageDiv.innerHTML = `<strong>Chatbot:</strong> ${text}<span class="timestamp">${time}</span>${thinkingHtml}`;
    }
    
    chatHistory.appendChild(messageDiv);
    chatHistory.scrollTop = chatHistory.scrollHeight;
}

// Add system message
function addSystemMessage(text) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message system';
    messageDiv.textContent = text;
    chatHistory.appendChild(messageDiv);
    chatHistory.scrollTop = chatHistory.scrollHeight;
}

// Clear chat
function clearChat() {
    if (confirm('Clear all messages?')) {
        chatHistory.innerHTML = '<div class="message system">Chat cleared. Start a new conversation!</div>';
        fetch(`${API_URL}/clear`, { method: 'POST' }).catch(err => console.log(err));
    }
}

// Show info
function showRAGInfo() {
    const modal = document.createElement('div');
    modal.className = 'modal';
    modal.innerHTML = `
        <div class="modal-content">
            <span class="modal-close" onclick="this.parentElement.parentElement.remove()">&times;</span>
            <div class="modal-header">About This Chatbot</div>
            
            <div class="info-section">
                <h3>AI Model</h3>
                <p>Uses Llama 2 (via Ollama) or Local Transformers with RAG system.</p>
            </div>
            
            <div class="info-section">
                <h3>Features</h3>
                <p>Real-time weather info, RAG Database, Multi-city support, Thinking process display.</p>
            </div>
            
            <div class="info-section">
                <h3>Covered Cities</h3>
                <p>Mumbai, Delhi, Bangalore, Chennai, Kolkata, Hyderabad, and more.</p>
            </div>
            
            <div class="info-section">
                <h3>Example Questions</h3>
                <p>
                    - What's the current weather in Mumbai?<br>
                    - When is monsoon season?<br>
                    - What's the weather like in Delhi?<br>
                    - Best time to visit India?<br>
                    - Tell me about summer weather
                </p>
            </div>
            
            <div class="info-section">
                <h3>Current Setup</h3>
                <p>
                    Model: <strong>${modelInfo.model || 'Loading...'}</strong><br>
                    Ollama: ${modelInfo.ollama ? '<strong style="color:green">Running</strong>' : '<strong style="color:red">Not running (using fallback)</strong>'}<br>
                    RAG: <strong style="color:green">Active</strong>
                </p>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    modal.style.display = 'block';
    modal.onclick = function(event) {
        if (event.target == modal) {
            modal.remove();
        }
    };
}
