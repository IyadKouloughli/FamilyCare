from openai import OpenAI  # Import the library used to connect to the AI model
from src.core.config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, MODEL_NAME, PRIORITY_CONTACTS  # Import configuration constants

# The ResponseAgent is the "Voice" of the AI, responsible for generating a natural, human-like reply
class ResponseAgent:
    def __init__(self):
        # Create an AI client that points to OpenRouter using your credentials
        self.client = OpenAI(
            base_url=OPENROUTER_BASE_URL,
            api_key=OPENROUTER_API_KEY,
        )

    def generate_response(self, contact_name: str, message: str, emotion_data: dict, context: str) -> str:
        # Step 1: Look up the "Personality Profile" for this specific family member
        # If the member is not found, it uses a generic "Neutral" profile as a fallback
        profile = PRIORITY_CONTACTS.get(contact_name, {
            "tone": "Neutral",
            "style": "Polite",
            "description": "General contact."
        })

        # Step 2: Build the 'System Prompt'. This is the master instruction for the AI.
        # It tells the AI who it is pretending to be and what rules it must follow.
        system_prompt = f"""
        You are simulating a human (me) responding to a family member on WhatsApp.
        
        Identity context:
        Contact: {contact_name}
        Relation: {profile.get('relation', 'External')}
        Profile Context: {profile.get('description', 'Neutral contact.')}
        Your Required Tone: {profile.get('tone', 'Neutral')}
        Your Required Style: {profile.get('style', 'Polite')}

        Constraints (Strict Rules):
        - NEVER mention you are an AI or automation. (You must stay in character!)
        - NEVER use formal education terms, religion, or technical jargon unless natural for the relationship.
        - Keep it extremely natural, like a quick text message.
        - Use emojis sparingly and appropriately for the contact (not every time and not many).
        - If the relation is 'Mother', be very warm and reassuring.
        - If the relation is 'Father', be very respectful, direct, and concise. No rambling.
        - If the relation is 'Brother', be casual, funny, and use more jokes.
        - If the relation is 'Sister', be very sweet, supportive, and use more emojis than usual.

        Memory/Recent Context (Helps the AI remember what was just said):
        {context}

        Message to respond to: "{message}"
        Detected Emotion from EmotionAgent: {emotion_data}
        """

        # Step 3: Send the instruction and the user's message to the AI
        response = self.client.chat.completions.create(
            model=MODEL_NAME,  # Use the model defined in your .env
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ]
        )

        # Step 4: Extract and return the final text message drafted by the AI
        return response.choices[0].message.content
