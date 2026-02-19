import json
from openai import OpenAI
from pydantic import BaseModel
from src.core.config import EMERGENCY_KEYWORDS, OPENROUTER_API_KEY, OPENROUTER_BASE_URL, MODEL_NAME

# Structure for the safety analysis result
class SafetyAnalysis(BaseModel):
    is_emergency: bool        # Traditional emergency (accident, police, etc.)
    contains_privacy_leak: bool # Asking about other family members or third parties
    is_scheduling: bool       # Trying to meet, set a date, or asking for a location
    reason: str               # Short explanation of why it was flagged

# The GuardAgent acts as a safety filter to prevent automated replies in sensitive situations
class GuardAgent:
    def __init__(self):
        self.client = OpenAI(
            base_url=OPENROUTER_BASE_URL,
            api_key=OPENROUTER_API_KEY,
        )
        self.emergency_keywords = EMERGENCY_KEYWORDS

    def analyze_safety(self, message: str) -> SafetyAnalysis:
        """
        Uses AI to determine if the message is too sensitive for an automated reply.
        Matches Privacy and Scheduling rules requested by the user.
        """
        message_lower = message.lower()
        
        # 1. Quick keyword check for basic emergencies (save API costs)
        for keyword in self.emergency_keywords:
            if keyword in message_lower:
                return SafetyAnalysis(
                    is_emergency=True, 
                    contains_privacy_leak=False, 
                    is_scheduling=False, 
                    reason=f"Matched emergency keyword: {keyword}"
                )

        # 2. AI-based Deep Analysis for Privacy and Scheduling
        prompt = f"""
        Analyze the following person's message for security violations:
        
        VIOLATION 1: Privacy Leak
        - Is the person asking anything about ANOTHER person? 
        - This includes family (mother, father, brother, sister) or anyone else.
        - Examples to BLOCK: "Where is Said?", "What is mom doing?", "Is Omar coming?"
        
        VIOLATION 2: Scheduling & Plans
        - Is the person asking for ANY place, address, location, time, or date?
        - Is the person asking to meet up or planning ANY future event?
        - Examples to BLOCK: "Let's meet", "Where is the restaurant?", "Are you free at 5?", "Can we see each other tomorrow?"
        
        Return ONLY a JSON object with:
        - "is_emergency": boolean
        - "contains_privacy_leak": boolean (True if they ask about others)
        - "is_scheduling": boolean (True if they ask to meet/date/place/location)
        - "reason": string (Short explanation of what was violated)

        Message: "{message}"
        """

        try:
            response = self.client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": "You are a total privacy guard. You MUST block any questions about other people or meeting plans. Respond ONLY with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            content = response.choices[0].message.content
            # Why convert JSON to a Python Dictionary?
            # This is a very common step in API development.

            # JSON is just text: When the AI model replies, it sends a long string of characters. To Python, it's just one big piece of text: "{ "is_emergency": true, ... }"
            # Dictionaries are objects: Python cannot easily read the "inside" of a string. By using json.loads(content), we turn that text into a Dictionary.
            # The benefit: Once it's a dictionary, you can ask Python for specific pieces of information by name, like data["is_emergency"]. You can't do that if it's still just a string!
            data = json.loads(content)
            return SafetyAnalysis(**data)
        except Exception as e:
            print(f"GuardAgent AI Error: {e}")
            return SafetyAnalysis(is_emergency=False, contains_privacy_leak=False, is_scheduling=False, reason="Safety check failed (error)")

    def should_escalate(self, message: str, emotion_data: dict, safety_data: SafetyAnalysis = None) -> bool:
        """
        Final safety decision. 
        If safety_data is provided, it uses those results. Otherwise, it runs analysis.
        """
        analysis = safety_data or self.analyze_safety(message)
        
        # Escalate if: Emergency OR Privacy Leak OR Scheduling detected
        if analysis.is_emergency or analysis.contains_privacy_leak or analysis.is_scheduling:
            return True

        # Also escalate if emotion is too intense
        if emotion_data.get("intensity", 0) >= 9 and emotion_data.get("primary_emotion") in ["worry", "anger"]:
            return True
            
        return False

    def get_escalation_alert(self, contact_name: str, message: str, safety_reason: str = "Policy Violation") -> str:
        """Generates the text for a notification to the owner."""
        return f"""
        🚨 PRIVACY/SAFETY ALERT 🚨
        From: {contact_name}
        Why: {safety_reason}
        ---
        Message: "{message}"
        
        Action: Automated reply was blocked.
        """
