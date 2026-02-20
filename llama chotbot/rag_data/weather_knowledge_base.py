"""
RAG Database for Weather Information
Contains weather data for India
"""

WEATHER_KNOWLEDGE_BASE = {
    "seasons": {
        "monsoon": {
            "months": "June-September",
            "description": "Southwest monsoon brings heavy rainfall",
            "rainfall": "600-1000mm monthly",
            "temperature": "25-30°C",
            "precautions": "Avoid travel, landslide warnings, flooding risks"
        },
        "summer": {
            "months": "March-May",
            "description": "Very hot and dry season",
            "rainfall": "Minimal",
            "temperature": "30-45°C",
            "precautions": "Stay hydrated, use sunscreen, avoid noon sun"
        },
        "winter": {
            "months": "November-February",
            "description": "Cool and dry season",
            "rainfall": "Light",
            "temperature": "15-25°C",
            "precautions": "Early mornings can be cold, use warm clothing"
        },
        "northeast_monsoon": {
            "months": "October-December",
            "description": "Brings rain to Southern India",
            "rainfall": "300-500mm",
            "temperature": "20-28°C",
            "precautions": "Coastal flooding possible"
        }
    },
    "cities": {
        "Mumbai": {
            "region": "Western Coast (Maharashtra)",
            "climate": "Tropical, humid",
            "avg_temp": "25-35°C",
            "humidity": "70-80%",
            "annual_rainfall": "2000mm",
            "best_season": "November-February",
            "monsoon_months": "June-September"
        },
        "Delhi": {
            "region": "Northern Plains",
            "climate": "Semi-arid, extreme",
            "avg_temp": "5-40°C",
            "humidity": "40-70%",
            "annual_rainfall": "700mm",
            "best_season": "November-January",
            "monsoon_months": "July-September"
        },
        "Bangalore": {
            "region": "Southern Plateau",
            "climate": "Subtropical, moderate",
            "avg_temp": "15-35°C",
            "humidity": "60-75%",
            "annual_rainfall": "900mm",
            "best_season": "October-March",
            "monsoon_months": "May-September"
        },
        "Chennai": {
            "region": "Southern Coast (Tamil Nadu)",
            "climate": "Tropical, very humid",
            "avg_temp": "20-35°C",
            "humidity": "70-80%",
            "annual_rainfall": "1400mm",
            "best_season": "December-February",
            "monsoon_months": "October-December"
        },
        "Kolkata": {
            "region": "Eastern Rivers (West Bengal)",
            "climate": "Tropical, humid subtropical",
            "avg_temp": "10-40°C",
            "humidity": "60-80%",
            "annual_rainfall": "1500mm",
            "best_season": "November-February",
            "monsoon_months": "June-September"
        },
        "Hyderabad": {
            "region": "South-central Plateau",
            "climate": "Semi-arid to subtropical",
            "avg_temp": "15-40°C",
            "humidity": "45-70%",
            "annual_rainfall": "800mm",
            "best_season": "October-March",
            "monsoon_months": "June-September"
        },
        "Jaipur": {
            "region": "Western Arid Zone (Rajasthan)",
            "climate": "Hot arid desert",
            "avg_temp": "10-45°C",
            "humidity": "30-50%",
            "annual_rainfall": "550mm",
            "best_season": "October-March",
            "monsoon_months": "July-August"
        },
        "Goa": {
            "region": "Western Coast",
            "climate": "Tropical humid",
            "avg_temp": "20-35°C",
            "humidity": "75-85%",
            "annual_rainfall": "2500mm (highest)",
            "best_season": "December-February",
            "monsoon_months": "June-September"
        }
    },
    "weather_phenomena": {
        "monsoon": {
            "definition": "Seasonal wind reversal bringing heavy rain",
            "southwest_monsoon": "Occurs June-September, affects most of India",
            "northeast_monsoon": "Occurs October-December, affects southern coast",
            "impact": "Crucial for agriculture, affects 80% of rainfall"
        },
        "cyclone": {
            "definition": "Severe tropical storm system",
            "season": "May-June and September-November",
            "affected_regions": "Coastal areas, especially Bay of Bengal",
            "precautions": "Evacuate coastal areas, stay indoors, secure property"
        },
        "heat_wave": {
            "definition": "Prolonged period of abnormally high temperature",
            "typical_temp": "Above 40-45°C",
            "season": "April-June",
            "health_risks": "Heat stroke, dehydration",
            "precautions": "Drink water, avoid sunlight, use cooling methods"
        },
        "cold_wave": {
            "definition": "Unusually cold temperatures",
            "typical_temp": "Below 10°C",
            "season": "December-January",
            "regions": "Northern India",
            "precautions": "Wear warm clothing, heat exposure dangerous for kids/elderly"
        },
        "fog": {
            "definition": "Dense fog reducing visibility",
            "season": "November-February",
            "regions": "Northern India, especially Indo-Gangetic plain",
            "risks": "Traffic accidents, respiratory issues",
            "precautions": "Drive carefully, use lights, wear masks"
        },
        "dust_storm": {
            "definition": "Strong winds carrying dust",
            "season": "April-May",
            "regions": "Northern and Central India",
            "impacts": "Low visibility, damaged crops, dust storms",
            "precautions": "Wear masks, stay indoors, secure loose items"
        },
        "hailstorm": {
            "definition": "Precipitation in form of ice balls",
            "season": "March-April and September",
            "regions": "Northern plains",
            "impacts": "Crop damage, property damage",
            "precautions": "Take shelter, avoid travel"
        },
        "lightning": {
            "definition": "Electrical discharge during storms",
            "season": "Monsoon season",
            "regions": "Coastal and mountainous areas",
            "risks": "Deaths and injuries",
            "precautions": "Avoid trees, don't use phones, stay indoors"
        }
    },
    "health_alerts": {
        "heat_stroke": "Symptoms: high temp, dizziness, nausea. Action: Move to shade, drink water, see doctor",
        "cold_exposure": "Symptoms: trembling, numbness. Action: Move to warm place, drink hot beverage",
        "respiratory_issues": "During high pollution/fog. Action: Wear N95 masks, avoid travel",
        "water_borne_disease": "During monsoon. Action: Drink boiled water, maintain hygiene",
        "vector_borne_disease": "During/after monsoon (dengue, malaria). Action: Use mosquito nets, repellent"
    },
    "agricultural_impact": {
        "kharif_crops": "Sown during monsoon (June-September), harvested Oct-Nov. Crops: rice, cotton, sugarcane",
        "rabi_crops": "Sown after monsoon (Nov-Dec), harvested March-April. Crops: wheat, pulses",
        "summer_crops": "Sown in summer (Feb-March), short duration crops",
        "rainfall_important": "70-80% of water for agriculture comes from monsoon"
    },
    "emergency_contacts": {
        "disaster_management": "Dial 108 for emergency",
        "weather_info": "IMD - India Meteorological Department: imd.gov.in",
        "cyclone_warning": "Check NDMA website for warnings"
    }
}

def get_rag_context(query: str) -> list:
    """Extract relevant context from knowledge base based on query"""
    query_lower = query.lower()
    relevant_info = []
    
    # Search through all categories
    for category, data in WEATHER_KNOWLEDGE_BASE.items():
        if isinstance(data, dict):
            for key, value in data.items():
                key_str = str(key).lower()
                if key_str in query_lower:
                    relevant_info.append((key, value))
    
    return relevant_info if relevant_info else []
