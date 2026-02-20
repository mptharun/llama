"""
Llama Model Integration
Supports both Ollama and local transformers-based models
"""

import os
from python_thinker import get_thinker

def get_ollama_response(prompt):
    """Get response from Ollama Llama3.2 model"""
    try:
        import requests
        
        response = requests.post(
            'http://localhost:11434/api/generate',
            json={
                'model': 'llama3.2',
                'prompt': prompt,
                'stream': False,
                'temperature': 0.7,
                'num_predict': 128
            },
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json().get('response', None)
        return None
    
    except Exception as e:
        print("Ollama Error:", str(e))
        return None

def generate_llama_response(user_input, context):
    """Generate response using available Llama model with enhanced reasoning"""
    
    # Use Python Thinker for enhanced reasoning
    thinker = get_thinker()
    thinking_result = thinker.think_through_problem(user_input, context)
    
    # Build enhanced prompt based on thinking
    prompt = thinker.get_enhanced_prompt(user_input, context, thinking_result)
    
    # Try Ollama first (if available)
    ollama_response = get_ollama_response(prompt)
    if ollama_response:
        return ollama_response

    # If Ollama not available, try local HF serving wrapper
    try:
        import requests
        hf_resp = requests.post('http://127.0.0.1:7861/api/generate', json={'prompt': prompt, 'temperature': 0.7, 'num_predict': 256}, timeout=10)
        if hf_resp.status_code == 200:
            return hf_resp.json().get('response')
    except Exception:
        pass

    # If all fails, return None to let backend fallback to RAG
    return None


def check_ollama_available():
    """Check if Ollama is available"""
    try:
        import requests
        response = requests.get('http://localhost:11434/api/tags', timeout=2)
        return response.status_code == 200
    except:
        return False

def get_thinking_analysis(user_input, context):
    """Get the AI thinking analysis for a query"""
    thinker = get_thinker()
    thinking_result = thinker.think_through_problem(user_input, context)
    return thinking_result

def setup_ollama():
    """Provide instructions for Ollama setup"""
    instructions = """
    OLLAMA SETUP INSTRUCTIONS:
    
    1. Download Ollama from: https://ollama.ai/download
    
    2. Install and run Ollama
    
    3. In a terminal, pull the Llama2 model:
       ollama pull llama2
    
    4. Keep Ollama running in background
    
    5. The chatbot will automatically detect and use Ollama
    
    Current Status: Ollama not running
    Using: RAG Database with smart pattern matching
    """
    return instructions
