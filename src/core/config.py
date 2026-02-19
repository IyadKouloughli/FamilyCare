import os  # Standard library for interacting with the operating system (env variables)
from dotenv import load_dotenv  # Library to load variables from a .env file into os.environ

# Automatically load secret keys and settings from the .env file
load_dotenv()

# --- AI API Configuration ---
# Your unique security key for the AI provider (OpenRouter)
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
# The web address where we send requests to the AI
OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
# The specific AI "Brain" model we want to use (e.g., aurora-alpha)
MODEL_NAME = os.getenv("MODEL_NAME", "name of the model") # e.g : ("MODEL_NAME", "openrouter/gemini2.5")

# --- WhatsApp Connectivity (Placeholders for real integration) ---
# Token used to prove the identity of the WhatsApp app
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
# The unique ID of your WhatsApp phone number account
WHATSAPP_PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
# Your own phone number, used for receiving emergency alerts from the agent
MY_PHONE_NUMBER = os.getenv("MY_PHONE_NUMBER")
# Secret token for Meta to verify your webhook
WHATSAPP_VERIFY_TOKEN = os.getenv("WHATSAPP_VERIFY_TOKEN", "paste whatsapp verify token") # e.g : ("WHATSAPP_VERIFY_TOKEN", "family_care")

import json

# --- Family Profiles & Personalities ---
def load_contacts():
    """Loads family members from contacts.json if it exists."""
    contacts_path = "contacts.json"
    if os.path.exists(contacts_path):
        with open(contacts_path, 'r', encoding='utf-8') as f:
            try:
                contacts_list = json.load(f)
                # Convert list to a dictionary keyed by name for fast lookup
                return {c["name"]: c for c in contacts_list}
            except Exception as e:
                print(f"Config: Error loading contacts.json: {e}")
    return {}

# This dictionary defines who the AI is allowed to talk to and how it should act with them
PRIORITY_CONTACTS = load_contacts()

# Helper to check if a contact is a specific relation
def is_relation(contact_name, target_relation):
    contact = PRIORITY_CONTACTS.get(contact_name)
    if contact and contact.get("relation") == target_relation:
        return True
    return False

# --- Safety & Emergency Settings ---
# If any of these words appear in a message, the AI will STOP and alert you immediately
EMERGENCY_KEYWORDS = [
    "hospital", "accident", "police", "emergency", 
    "urgent call me", "call me immediately", "important news", "urgent"
]

# --- Human Simulation Settings ---
# These control the "thinking" time the AI pretends to take before replying
MIN_DELAY = 120  # Minimum wait: 2 minutes (so it doesn't look like a fast robot)
MAX_DELAY = 660  # Maximum wait: 11 minutes (so it looks like you were busy then saw it)
