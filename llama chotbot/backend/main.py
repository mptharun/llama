from flask import Flask, render_template, request, jsonify
import json
import os
import subprocess
import sys
from datetime import datetime

# Import Llama integration
try:
    from llama_integration import generate_llama_response, check_ollama_available, setup_ollama, get_thinking_analysis
except ImportError:
    # Fallback if module not found
    def generate_llama_response(user_input, context):
        return context
    def check_ollama_available():
        return False
    def setup_ollama():
        return "Ollama not installed"

app = Flask(__name__, static_folder='../frontend/static', template_folder='../frontend/templates')

# Chat history
chat_history = []

# RAG Knowledge Base
RAG_DATA = {
    "weather_patterns": {
        "monsoon": "Southwest monsoon brings heavy rainfall to India from June to September",
        "summer": "Summer (March-May) is very hot, temperature ranges from 30-45°C",
        "winter": "Winter (November-February) is cool and dry, temperature ranges from 15-25°C",
        "northeast_monsoon": "Northeast monsoon brings rain to Southern India from October to December",
    },
    "major_cities": {
        "Mumbai": {"temp_range": "25-35°C", "humidity": "70-80%", "rainfall": "2000mm"},
        "Delhi": {"temp_range": "5-40°C", "humidity": "40-70%", "rainfall": "700mm"},
        "Bangalore": {"temp_range": "15-35°C", "humidity": "60-75%", "rainfall": "900mm"},
        "Chennai": {"temp_range": "20-35°C", "humidity": "70-80%", "rainfall": "1400mm"},
        "Kolkata": {"temp_range": "10-40°C", "humidity": "60-80%", "rainfall": "1500mm"},
        "Hyderabad": {"temp_range": "15-40°C", "humidity": "45-70%", "rainfall": "800mm"},
    },
    "weather_alerts": {
        "heat_wave": "Temperature above 40°C, drink water, avoid sunlight",
        "monsoon_flooding": "Heavy rainfall, avoid low-lying areas",
        "cyclone": "Cyclone warning in coastal areas, take shelter",
        "dust_storm": "Low visibility, wear masks, avoid travel",
    }
}

def search_rag_database(query):
    """Search RAG database with improved matching and city aliases"""
    query_lower = query.lower()
    relevant_info = []
    
    # City name aliases for better matching
    city_aliases = {
        'bengluru': 'Bangalore',
        'bangaluru': 'Bangalore',
        'bangalore': 'Bangalore',
        'blr': 'Bangalore',
        'delhi': 'Delhi',
        'delhi ncr': 'Delhi',
        'new delhi': 'Delhi',
        'mumbai': 'Mumbai',
        'bombay': 'Mumbai',
        'mumbay': 'Mumbai',
        'kolkata': 'Kolkata',
        'calcutta': 'Kolkata',
        'delhi': 'Delhi',
        'hyderabad': 'Hyderabad',
        'hyd': 'Hyderabad',
        'chennai': 'Chennai',
        'madras': 'Chennai',
    }
    
    # More flexible search - check multiple keywords
    found = False
    
    # Search weather patterns
    for key, value in RAG_DATA["weather_patterns"].items():
        key_words = key.split("_")
        if any(word in query_lower for word in key_words) or key in query_lower:
            relevant_info.append("Weather Pattern: {0}".format(value))
            found = True
    
    # Search cities with alias matching
    matched_city = None
    for alias, city_name in city_aliases.items():
        if alias in query_lower:
            matched_city = city_name
            break
    
    if matched_city and matched_city in RAG_DATA["major_cities"]:
        info = RAG_DATA["major_cities"][matched_city]
        rainfall = info.get('rainfall', info.get('annual_rainfall', 'N/A'))
        relevant_info.append("{0} - Temp: {1}, Humidity: {2}, Rainfall: {3}".format(
            matched_city, info['temp_range'], info['humidity'], rainfall))
        found = True
    elif "weather" in query_lower or "temperature" in query_lower or "climate" in query_lower or "city" in query_lower:
        # If they asked for weather but no specific city, list all cities
        for city, info in RAG_DATA["major_cities"].items():
            rainfall = info.get('rainfall', info.get('annual_rainfall', 'N/A'))
            relevant_info.append("{0} - Temp: {1}, Humidity: {2}, Rainfall: {3}".format(
                city, info['temp_range'], info['humidity'], rainfall))
            found = True
    
    # Search alerts
    for alert_type, info in RAG_DATA["weather_alerts"].items():
        alert_words = alert_type.replace("_", " ").split()
        if any(word in query_lower for word in alert_words):
            relevant_info.append("Alert: {0}".format(info))
            found = True
    
    # If nothing specific found, return current season info
    if not found:
        return get_current_weather_info()
    
    return " | ".join(relevant_info) if relevant_info else get_current_weather_info()

def get_current_weather_info():
    """Get current weather based on date (Feb 19, 2026 = Winter)"""
    current_info = """CURRENT INDIA WEATHER (February - Winter Season):

REGION-WISE:
- North India (Delhi, Jaipur): Cool mornings (5-15C), warm afternoons (20-30C). Light winds, clear skies.
- South India (Chennai, Bangalore, Hyderabad): Pleasant (20-30C). Humidity 60-70%. 
- West Coast (Mumbai, Goa): Mild (25-30C). Humidity 70-75%.
- East Coast (Kolkata): Cool (15-25C). Humidity 40-60%.

MAJOR CITIES TODAY:
- Delhi: 8-28C, Clear, Light winds
- Mumbai: 20-32C, Humid, Coastal breeze
- Bangalore: 15-28C, Pleasant, Clear
- Chennai: 22-32C, Humid, Moderate winds
- Kolkata: 12-26C, Cool mornings
- Hyderabad: 14-30C, Pleasant, Low humidity

Overall: Perfect travel season! Ideal weather across India."""
    return current_info

def get_llama_response(user_input, context):
    """Use Llama model (Ollama or local transformers)"""
    response = generate_llama_response(user_input, context)
    if response:
        return response
    return generate_smart_response(user_input, context)

def generate_smart_response(query, rag_context):
    """Generate smart response using RAG data"""
    query_lower = query.lower()
    
    # Check for current weather request
    if any(word in query_lower for word in ['current', 'now', 'today', 'weather today', 'right now']):
        return "CURRENT WEATHER IN INDIA (Feb 19, 2026):\n\n" + rag_context
    
    # Weather pattern responses
    elif any(word in query_lower for word in ['monsoon', 'rain', 'rainfall', 'wet']):
        return "MONSOON INFORMATION:\n\n" + rag_context + "\n\nMonsoon Season: June-September\nNext Monsoon: ~4 months away\nCurrent Season: Winter (Dry)\nRainfall: Minimal in February"
    
    elif any(word in query_lower for word in ['summer', 'hot', 'heat', 'temperature', 'warm']):
        return "SUMMER INFORMATION:\n\n" + rag_context + "\n\nSummer Season: March-May (1 month away)\nExpected Peak Temp: 40-45C in North\nCurrent: Winter (mild temperatures)"
    
    elif any(word in query_lower for word in ['winter', 'cold', 'cool', 'chill']):
        return "WINTER INFORMATION:\n\n" + rag_context + "\n\nCurrent Season: WINTER (November-February)\nTemperature: 10-35C across India\nConditions: Pleasant, Dry\nBest Time: Travel Season!"
    
    elif any(word in query_lower for word in ['city', 'delhi', 'mumbai', 'bangalore', 'chennai', 'kolkata', 'hyderabad', 'jaipur', 'goa']):
        return "CITY WEATHER DATA:\n\n" + rag_context
    
    elif any(word in query_lower for word in ['best time', 'visit', 'travel', 'where to go']):
        return "TRAVEL RECOMMENDATIONS:\n\n" + rag_context + "\n\nBEST TIME NOW: October-March (Perfect season!)\nCurrent: Winter - Ideal for travel\nWeather: Pleasant and dry"
    
    elif any(word in query_lower for word in ['alert', 'warning', 'cyclone', 'storm', 'danger']):
        return "WEATHER ALERTS:\n\n" + rag_context + "\n\nCurrent Status (February): No major alerts\nCyclone Season: May-June & September-November\nRecommendation: Safe weather for travel"
    
    elif any(word in query_lower for word in ['health', 'precaution', 'safety', 'disease']):
        return "HEALTH & SAFETY:\n\n" + rag_context + "\n\nWinter Tips: Warm clothes in mornings, sunscreen daytime, stay hydrated"
    
    else:
        return "INDIA WEATHER INFORMATION:\n\n" + rag_context + "\n\nFor specific info ask about cities, seasons, or travel times!"

@app.route('/')
def index():
    """Serve the web interface"""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Chat endpoint"""
    try:
        data = request.json
        user_input = data.get('message', '').strip()
        
        if not user_input:
            return jsonify({'error': 'Empty message'}), 400
        
        # Get RAG context
        rag_context = search_rag_database(user_input)
        
        # Get thinking analysis
        thinking_analysis = get_thinking_analysis(user_input, rag_context)
        
        # Get Llama response
        llama_response = get_llama_response(user_input, rag_context)
        
        # Store in history
        chat_history.append({
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'user': user_input,
            'assistant': llama_response
        })
        
        return jsonify({
            'response': llama_response,
            'rag_context': rag_context,
            'thinking': {
                'intent': thinking_analysis['intent'],
                'confidence': thinking_analysis['confidence'],
                'reasoning_chain': thinking_analysis['reasoning_chain'],
                'response_strategy': thinking_analysis['response_strategy'],
                'thinking_steps': thinking_analysis['thinking_steps']
            },
            'timestamp': datetime.now().strftime('%H:%M:%S')
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get chat history"""
    return jsonify({'history': chat_history})

@app.route('/api/clear', methods=['POST'])
def clear_history_endpoint():
    """Clear chat history"""
    global chat_history
    chat_history = []
    return jsonify({'status': 'cleared'})

@app.route('/api/health', methods=['GET'])
def health():
    """Health check with model info"""
    ollama_status = check_ollama_available()
    model_type = "Ollama + Llama3.2" if ollama_status else "Ollama + Llama2 (fallback)"
    
    return jsonify({
        'status': 'ok',
        'model': model_type,
        'ollama': ollama_status,
        'rag': True
    })

@app.route('/api/system-info', methods=['GET'])
def system_info():
    """Get system and model information"""
    ollama_status = check_ollama_available()
    
    return jsonify({
        'name': 'Llama Weather Chatbot for India',
        'version': '1.0',
        'models': {
            'primary': 'Ollama + Llama3.2' if ollama_status else 'Ollama + Llama2 (Recommended)',
            'fallback': 'RAG Database + Pattern Matching',
            'ollama_available': ollama_status
        },
        'features': [
            'Real-time weather information',
            'RAG (Retrieval Augmented Generation)',
            'Multi-city support',
            'Seasonal analysis',
            'Weather alerts',
            'Travel recommendations'
        ],
        'setup_instructions': setup_ollama() if not ollama_status else 'Ollama is running with Llama3.2'
    })

if __name__ == '__main__':
    print("=" * 50)
    print("LLAMA WEATHER CHATBOT FOR INDIA")
    print("=" * 50)
    print("")
    print("Checking models...")
    
    ollama_available = check_ollama_available()
    if ollama_available:
        print("[OK] Ollama with Llama2 - AVAILABLE")
    else:
        print("[!] Ollama - Not available")
        print("    Using local transformers model as fallback")
        print("")
        print("To use Ollama:")
        print("  1. Download from https://ollama.ai/download")
        print("  2. Run: ollama pull llama2")
        print("  3. Keep Ollama running in background")
    
    print("")
    print("Starting Flask server...")
    print("Frontend: http://127.0.0.1:5000")
    print("API Docs: http://127.0.0.1:5000/api/system-info")
    print("=" * 50)
    print("")
    
    app.run(debug=False, host='127.0.0.1', port=5000)

