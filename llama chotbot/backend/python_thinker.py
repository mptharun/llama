"""
Python Thinker - Enhanced Reasoning Module for Llama Chatbot
Implements chain-of-thought reasoning and step-by-step problem solving
"""

import json
import re
from typing import Dict, List, Tuple

class PythonThinker:
    """Enhanced reasoning engine for complex weather queries"""
    
    def __init__(self):
        self.reasoning_steps = []
        self.confidence_level = 0.0
        
    def analyze_query(self, user_query: str) -> Dict:
        """Analyze the user query and extract intent"""
        query_lower = user_query.lower()
        
        intent = {
            "type": self._detect_query_type(query_lower),
            "keywords": self._extract_keywords(query_lower),
            "entities": self._extract_entities(query_lower),
            "complexity": self._assess_complexity(user_query)
        }
        
        msg = "Query Analysis: {} (Complexity: {})".format(intent['type'], intent['complexity'])
        self.reasoning_steps.append(msg)
        return intent
    
    def _detect_query_type(self, query: str) -> str:
        """Detect the type of weather query"""
        if any(word in query for word in ["when", "what time", "which month", "when does"]):
            return "temporal"
        elif any(word in query for word in ["where", "which city", "which area", "region"]):
            return "spatial"
        elif any(word in query for word in ["how much", "how many", "what amount", "rainfall", "temperature"]):
            return "quantitative"
        elif any(word in query for word in ["why", "reason", "cause", "because"]):
            return "causal"
        elif any(word in query for word in ["what if", "would", "could", "might"]):
            return "hypothetical"
        else:
            return "general"
    
    def _extract_keywords(self, query: str) -> List[str]:
        """Extract important keywords from query"""
        weather_keywords = [
            "monsoon", "summer", "winter", "temperature", "rainfall", "humidity",
            "cyclone", "heat wave", "flooding", "weather", "climate", "season",
            "hot", "cold", "rain", "dry", "wet", "humid", "wind", "storm"
        ]
        
        found_keywords = [kw for kw in weather_keywords if kw in query]
        self.reasoning_steps.append("Keywords Identified: {}".format(found_keywords))
        return found_keywords
    
    def _extract_entities(self, query: str) -> List[str]:
        """Extract location entities (cities, regions)"""
        cities = [
            "mumbai", "delhi", "bangalore", "chennai", "kolkata", "hyderabad",
            "pune", "ahmedabad", "jaipur", "lucknow", "chandigarh", "goa",
            "kerala", "rajasthan", "maharashtra", "tamil nadu", "karnataka"
        ]
        
        found_entities = [city for city in cities if city in query]
        self.reasoning_steps.append("Locations Detected: {}".format(found_entities))
        return found_entities
    
    def _assess_complexity(self, query: str) -> str:
        """Assess query complexity"""
        word_count = len(query.split())
        question_depth = query.count("?") + query.count("and") + query.count("or")
        
        if word_count > 20 or question_depth > 2:
            return "high"
        elif word_count > 10:
            return "medium"
        else:
            return "low"
    
    def think_through_problem(self, query: str, context: str = "") -> Dict:
        """Main thinking process - chain of thought reasoning"""
        self.reasoning_steps = []
        
        # Step 1: Analyze the query
        intent = self.analyze_query(query)
        
        # Step 2: Identify patterns
        patterns = self._identify_patterns(query, intent)
        
        # Step 3: Reasoning chain
        reasoning = self._build_reasoning_chain(intent, patterns, context)
        
        # Step 4: Formulate response strategy
        strategy = self._formulate_strategy(intent, reasoning)
        
        # Step 5: Assess confidence
        self.confidence_level = self._assess_confidence(intent, patterns, reasoning)
        
        result = {
            "query": query,
            "intent": intent,
            "patterns": patterns,
            "reasoning_chain": reasoning,
            "response_strategy": strategy,
            "confidence": self.confidence_level,
            "thinking_steps": self.reasoning_steps
        }
        
        return result
    
    def _identify_patterns(self, query: str, intent: Dict) -> Dict:
        """Identify patterns in the query"""
        patterns = {
            "is_comparison": "vs" in query.lower() or "compare" in query.lower() or "difference" in query.lower(),
            "is_prediction": any(word in query.lower() for word in ["will", "would", "predict", "forecast", "expect"]),
            "is_seasonal": any(word in query.lower() for word in ["monsoon", "summer", "winter", "spring", "season"]),
            "is_urgent": any(word in query.lower() for word in ["now", "today", "immediately", "soon", "alert", "warning"]),
            "requires_multiple_factors": intent["complexity"] in ["medium", "high"]
        }
        
        active_patterns = [k for k, v in patterns.items() if v]
        self.reasoning_steps.append("Patterns Detected: {}".format(active_patterns))
        return patterns
    
    def _build_reasoning_chain(self, intent: Dict, patterns: Dict, context: str) -> List[str]:
        """Build a chain of reasoning"""
        chain = []
        
        # Reasoning based on query type
        if intent["type"] == "temporal":
            chain.append("Step 1: Identify the time reference (month/season)")
            chain.append("Step 2: Map to Indian weather patterns")
            chain.append("Step 3: Provide seasonal characteristics")
        
        elif intent["type"] == "spatial":
            chain.append("Step 1: Identify the location(s)")
            chain.append("Step 2: Check regional climate data")
            chain.append("Step 3: Consider geographical factors")
        
        elif intent["type"] == "quantitative":
            chain.append("Step 1: Identify what metric is being asked (temp, rainfall, etc.)")
            chain.append("Step 2: Look up the specific values")
            chain.append("Step 3: Provide ranges and context")
        
        elif intent["type"] == "causal":
            chain.append("Step 1: Identify the weather phenomenon")
            chain.append("Step 2: Explain the underlying causes")
            chain.append("Step 3: Provide scientific reasoning")
        
        elif intent["type"] == "hypothetical":
            chain.append("Step 1: Establish the hypothetical scenario")
            chain.append("Step 2: Consider climate factors")
            chain.append("Step 3: Provide reasoned prediction")
        
        # Add context-aware reasoning
        if patterns["is_comparison"]:
            chain.append("Compare and contrast the entities mentioned")
        
        if patterns["is_prediction"]:
            chain.append("Use historical patterns for prediction")
        
        if patterns["requires_multiple_factors"]:
            chain.append("Consider interdependent weather factors")
        
        self.reasoning_steps.extend(chain)
        return chain
    
    def _formulate_strategy(self, intent: Dict, reasoning: List[str]) -> str:
        """Formulate response strategy"""
        if "Step 1" in str(reasoning):
            strategy = "Structured step-by-step response"
        else:
            strategy = "Direct informational response"
        
        if intent["complexity"] == "high":
            strategy += " with detailed explanation"
        elif intent["complexity"] == "medium":
            strategy += " with moderate detail"
        else:
            strategy += " with concise answer"
        
        self.reasoning_steps.append("Response Strategy: {}".format(strategy))
        return strategy
    
    def _assess_confidence(self, intent: Dict, patterns: Dict, reasoning: List[str]) -> float:
        """Assess confidence in the AI's ability to answer"""
        confidence = 0.5  # Base confidence
        
        # Increase confidence based on patterns
        if intent["keywords"]:
            confidence += 0.2
        if intent["entities"]:
            confidence += 0.15
        if patterns["is_seasonal"]:
            confidence += 0.1
        
        # Adjust based on complexity
        if intent["complexity"] == "high":
            confidence -= 0.1
        elif intent["complexity"] == "low":
            confidence += 0.05
        
        confidence = min(confidence, 0.95)  # Cap at 95%
        self.reasoning_steps.append("Confidence Level: {:.0%}".format(confidence))
        
        return confidence
    
    def format_thinking_output(self, thinking_result: Dict) -> str:
        """Format thinking process for display"""
        output = "🧠 THINKING PROCESS:\n"
        output += "=" * 50 + "\n"
        
        for i, step in enumerate(thinking_result["thinking_steps"], 1):
            output += "{}. {}\n".format(i, step)
        
        output += "=" * 50 + "\n"
        output += "Confidence: {:.0%}\n".format(thinking_result['confidence'])
        output += "Response Strategy: {}\n".format(thinking_result['response_strategy'])
        output += "=" * 50 + "\n"
        
        return output
    
    def get_enhanced_prompt(self, user_query: str, context: str, thinking_result: Dict) -> str:
        """Generate enhanced prompt for LLM based on thinking"""
        keywords = ', '.join(thinking_result['intent']['keywords']) if thinking_result['intent']['keywords'] else 'None'
        locations = ', '.join(thinking_result['intent']['entities']) if thinking_result['intent']['entities'] else 'All India'
        reasoning_chain_str = chr(10).join(thinking_result['reasoning_chain'])
        
        enhanced_prompt = """You are an expert weather AI for India with advanced reasoning capabilities.

Based on the following analysis:
- Query Type: {}
- Keywords: {}
- Locations: {}
- Reasoning Approach: {}

Context: {}

User Question: {}

Please provide a comprehensive answer following this reasoning chain:
{}

Answer with confidence and clarity.""".format(
            thinking_result['intent']['type'],
            keywords,
            locations,
            thinking_result['response_strategy'],
            context,
            user_query,
            reasoning_chain_str
        )
        
        return enhanced_prompt


# Singleton instance
_thinker = None

def get_thinker() -> PythonThinker:
    """Get or create thinker instance"""
    global _thinker
    if _thinker is None:
        _thinker = PythonThinker()
    return _thinker
