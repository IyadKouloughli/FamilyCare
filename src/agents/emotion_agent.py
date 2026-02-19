import json  # Used to convert the AI's string response into a Python dictionary
from openai import OpenAI  # The library used to communicate with the OpenRouter/OpenAI API
from pydantic import BaseModel  # Helps define a clear structure for the data the AI returns
from src.core.config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, MODEL_NAME  # Import settings from our config file

# This class defines the exact "shape" of the emotional data we expect from the AI
class EmotionAnalysis(BaseModel):
    primary_emotion: str  # The name of the emotion (e.g., "worry", "anger")
    intensity: int        # A number from 1 to 10 showing how strong the emotion is
    urgency: str          # A label showing if the message needs a fast reply (low, medium, high)

# The main class responsible for analyzing the "feelings" in a message
class EmotionAgent:
    def __init__(self):
        # Create the AI client using the OpenRouter address and your personal API key
        self.client = OpenAI(
            base_url=OPENROUTER_BASE_URL,
            api_key=OPENROUTER_API_KEY,
        )

    def analyze(self, message: str) -> EmotionAnalysis:
        # This is the detailed instruction given to the AI 
        prompt = f"""
        Analyze the emotional tone of the following WhatsApp message from a family member.
        Return ONLY a JSON object with:
        - primary_emotion (e.g., worry, anger, stress, joy, neutral)
        - intensity (1-10)
        - urgency (low, medium, high)

        Message: "{message}"
        """
        
        # Send the request to the AI model
        response = self.client.chat.completions.create(
            model=MODEL_NAME,  # Use the model defined in your .env (e.g., aurora-alpha)
            messages=[
                # System role sets the "personality" and rules for the AI
                {"role": "system", "content": "You are an emotional intelligence expert for family dynamics. Respond ONLY with valid JSON."},
                # User role provides the actual instructions and the message to analyze
                {"role": "user", "content": prompt}
            ],
            # Force the AI to return the result in JSON format for easy parsing
            response_format={"type": "json_object"}
        )
        
        # Get the text content from the AI's response
        content = response.choices[0].message.content
        # Convert that text string into a Python dictionary
        data = json.loads(content)
        # Use Pydantic to turn the dictionary into a structured object and return it
        return EmotionAnalysis(**data)
