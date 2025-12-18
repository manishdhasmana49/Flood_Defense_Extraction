import requests
import json
import base64
from PIL import Image
import io
import os

class LLMAnalyzer:
    """
    Integrates with open-source LLM (Ollama/Llama) for enhanced structure analysis
    """
    def __init__(self, ollama_url="http://localhost:11434"):
        self.ollama_url = ollama_url
        self.model = "llama2"  # Can use llama2, mistral, or other models
        
    def analyze_structures(self, image_path, structures):
        """
        Use LLM to provide enhanced analysis of detected structures
        """
        try:
            # Create a detailed prompt with structure information
            prompt = self._create_analysis_prompt(structures)
            
            # Try to use Ollama API if available
            analysis = self._query_ollama(prompt)
            
            if not analysis:
                # Fallback to rule-based analysis
                analysis = self._fallback_analysis(structures)
            
            return analysis
            
        except Exception as e:
            print(f"LLM analysis error: {e}")
            return self._fallback_analysis(structures)
    
    def _create_analysis_prompt(self, structures):
        """Create a detailed prompt for LLM analysis"""
        structure_info = []
        for struct in structures:
            info = (
                f"- {struct['type']}: "
                f"Area {struct['area']:.0f} sq units, "
                f"Length {struct['length']:.0f} units, "
                f"Confidence {struct['confidence']*100:.0f}%"
            )
            structure_info.append(info)
        
        prompt = f"""Analyze these flood protection structures detected in a satellite image:

{chr(10).join(structure_info)}

Total structures detected: {len(structures)}

Please provide:
1. Assessment of the flood protection system's coverage and effectiveness
2. Identification of potential gaps or weaknesses
3. Recommendations for monitoring or improvements
4. Risk assessment based on structure types and distribution

Provide a concise, professional analysis (3-4 paragraphs)."""
        
        return prompt
    
    def _query_ollama(self, prompt):
        """Query Ollama API for LLM analysis"""
        try:
            # Check if Ollama is available
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "top_p": 0.9
                    }
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get('response', '')
            
        except requests.exceptions.RequestException as e:
            print(f"Ollama connection error: {e}")
            print("Tip: Install and run Ollama with 'ollama run llama2' for LLM features")
        
        return None
    
    def _fallback_analysis(self, structures):
        """Provide rule-based analysis when LLM is not available"""
        if not structures:
            return "No flood protection structures were detected in the satellite image."
        
        # Analyze structure types
        type_counts = {}
        total_length = 0
        total_area = 0
        avg_confidence = 0
        
        for struct in structures:
            struct_type = struct['type']
            type_counts[struct_type] = type_counts.get(struct_type, 0) + 1
            total_length += struct['length']
            total_area += struct['area']
            avg_confidence += struct['confidence']
        
        avg_confidence /= len(structures)
        
        # Generate analysis
        analysis_parts = []
        
        # Part 1: Summary
        summary = f"Analysis of Detected Flood Protection Infrastructure:\n\n"
        summary += f"A total of {len(structures)} flood protection structure(s) were identified in the satellite imagery. "
        summary += f"The detected structures include: {', '.join([f'{count} {stype}(s)' for stype, count in type_counts.items()])}. "
        summary += f"The average detection confidence is {avg_confidence*100:.1f}%, indicating {'high' if avg_confidence > 0.7 else 'moderate'} reliability of the automated detection.\n\n"
        analysis_parts.append(summary)
        
        # Part 2: Coverage Assessment
        coverage = "Infrastructure Coverage Assessment:\n"
        if len(structures) >= 5:
            coverage += "The area shows substantial flood protection infrastructure, suggesting comprehensive protection measures. "
        elif len(structures) >= 2:
            coverage += "The area has moderate flood protection infrastructure present. "
        else:
            coverage += "Limited flood protection infrastructure was detected in this area. "
        
        coverage += f"The total combined length of detected structures is approximately {total_length:.0f} units, "
        coverage += f"covering an area of {total_area:.0f} square units. "
        
        # Assess based on structure types
        if 'Levee' in type_counts:
            coverage += "The presence of levees indicates engineered embankments designed for flood containment. "
        if 'Flood Wall' in type_counts:
            coverage += "Flood walls detected suggest urban flood protection measures. "
        
        coverage += "\n\n"
        analysis_parts.append(coverage)
        
        # Part 3: Risk Assessment
        risk = "Risk Considerations:\n"
        if avg_confidence < 0.6:
            risk += "⚠️ Lower confidence scores suggest the need for ground-truthing and field verification of detected structures. "
        
        if len(structures) < 2:
            risk += "The limited number of detected structures may indicate inadequate flood protection coverage or gaps in the infrastructure network. "
        
        if 'Embankment' in type_counts and type_counts['Embankment'] > 2:
            risk += "Multiple embankments detected - these structures require regular monitoring for erosion and structural integrity. "
        
        risk += "Regular satellite monitoring is recommended to track changes in structure condition over time.\n\n"
        analysis_parts.append(risk)
        
        # Part 4: Recommendations
        recommendations = "Recommendations:\n"
        recommendations += "1. Conduct field surveys to validate the automated detections and assess actual structure conditions.\n"
        recommendations += "2. Monitor these structures regularly using multi-temporal satellite imagery to detect changes.\n"
        recommendations += "3. Consider LiDAR or high-resolution imagery for detailed elevation and structural analysis.\n"
        if len(structures) > 0:
            recommendations += "4. Develop a maintenance schedule prioritizing structures based on location and importance.\n"
        recommendations += "5. Integrate this geospatial data with hydrological models for comprehensive flood risk assessment."
        analysis_parts.append(recommendations)
        
        return ''.join(analysis_parts)
    
    def classify_structure_with_llm(self, structure_info):
        """Use LLM to classify individual structures (advanced feature)"""
        prompt = f"""Based on these characteristics, classify this flood protection structure:
        
Shape properties:
- Eccentricity: {structure_info.get('eccentricity', 'N/A')}
- Solidity: {structure_info.get('solidity', 'N/A')}
- Length: {structure_info.get('length', 'N/A')} units
- Area: {structure_info.get('area', 'N/A')} sq units

Classify as one of: Levee, Dike, Embankment, Flood Wall, or Revetment
Provide reasoning in one sentence."""
        
        try:
            response = self._query_ollama(prompt)
            if response:
                return response.strip()
        except:
            pass
        
        return None
