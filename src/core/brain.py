from src.agents.emotion_agent import EmotionAgent  # The engine that detects "how" the user feels
from src.agents.response_agent import ResponseAgent  # The engine that drafts the actual reply
from src.agents.guard_agent import GuardAgent  # The safety filter that blocks auto-replies for emergencies
from src.core.memory import MemorySystem  # The storage system for conversation history
from src.utils.humanizer import Humanizer  # The utility that adds typos and simulates delays
from src.core.config import PRIORITY_CONTACTS  # The list of family members allowed to talk to the AI

# The Brain is the "Conductor" of the orchestra. It doesn't do the work itself, 
# but it tells every other part when to work and what to do.
class Brain:
    def __init__(self):
        # We initialize all our specialized agents and systems here
        self.emotion_agent = EmotionAgent()
        self.response_agent = ResponseAgent()
        self.guard_agent = GuardAgent()
        self.memory = MemorySystem()
        self.humanizer = Humanizer()

    def process_incoming_message(self, contact_name: str, message: str):
        """
        The main workflow: Takes a message and decides whether to reply or escalate.
        """
        print(f"Brain: Processing message from {contact_name}: {message}")
        
        # 1. Identity Check: We only respond to people in our "Priority" list (like Mother, Father)
        if contact_name not in PRIORITY_CONTACTS:
            print(f"Brain: Contact {contact_name} is not in priority list. Ignoring.")
            return None

        # 2. Analyze Emotion: Ask the AI to tell us the tone, intensity, and urgency of the text
        emotion_data = self.emotion_agent.analyze(message)
        print(f"Brain: Detected emotion: {emotion_data.primary_emotion} (Intensity: {emotion_data.intensity})")

        # 3. Safety Check: Determine if this message violates Privacy or Scheduling rules
        safety_data = self.guard_agent.analyze_safety(message)
        print(f"Brain: Safety Analysis: contains_privacy={safety_data.contains_privacy_leak}, is_scheduling={safety_data.is_scheduling}")
        
        # We ask the GuardAgent if we should escalate based on keywords, intensity, OR safety rules
        if self.guard_agent.should_escalate(message, emotion_data.model_dump(), safety_data=safety_data):
            # Generate a specific alert based on WHY we are blocking the reply
            alert = self.guard_agent.get_escalation_alert(
                contact_name, 
                message, 
                safety_reason=safety_data.reason
            )
            print(f"Brain: {alert}")
            return {"action": "escalate", "alert": alert}

        # 4. Recall Memory: Get the last few things said in this conversation to give the AI context
        context = self.memory.get_recent_context(contact_name)

        # 5. Generate Response: Ask the AI to write a reply based on personality, emotion, and memory
        response = self.response_agent.generate_response(
            contact_name, message, emotion_data.dict(), context
        )

        # Safety Check: If AI returns an empty string, don't save it or send it
        if not response or len(response.strip()) == 0:
            print(f"Brain: AI returned an empty response. Falling back.")
            return {"action": "reply", "reply": "...", "delay_recommended": False}

        # 6. Humanize: Take the "perfect" AI reply and make it look like a human wrote it
        # This includes removing formal quotes and adding slight, natural typos.
        human_response = self.humanizer.format_for_whatsapp(response)
        human_response = self.humanizer.add_typos(human_response)
        
        print(f"Brain: Generated humanized response: {human_response}")

        # 7. Update Memory: Save this entire interaction so the AI remembers it next time
        self.memory.update_interaction(contact_name, message, human_response)

        # Finally, return the reply and a flag recommending a delay (to simulate typing time)
        return {
            "action": "reply",
            "reply": human_response,
            "delay_recommended": True
        }
