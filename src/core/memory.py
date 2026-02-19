import json  # Used for saving data to a file
import os  # Used to check if files exist
from datetime import datetime  # Used for timestamps

class MemorySystem:
    def __init__(self, storage_path="memory.json"):
        """
        Initializes the memory system. This is called when the program starts.
        It sets the file path where data is saved and loads any existing history.
        """
        # Path where conversation history will be stored permanently on the disk
        self.storage_path = storage_path
        # Load the saved data into the 'self.memory' dictionary so we can use it
        self.memory = self._load_memory()

    def _load_memory(self):
        """
        Internal function to read the 'memory.json' file.
        If the file doesn't exist yet, it creates a fresh, empty memory structure.
        """
        # Check if the memory file exists on your computer
        if os.path.exists(self.storage_path):
            # Open the file and read the JSON data into a Python dictionary
            with open(self.storage_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        # If no file exists (first time running), return a blank template
        return {"contacts": {}, "important_dates": [], "frequent_concerns": []}

    def _save_memory(self):
        """
        Internal function to save the current 'self.memory' dictionary back to the file.
        This ensures that even if you close the program, the AI won't forget the chat.
        """
        # Write the data to the disk in a readable JSON format
        with open(self.storage_path, 'w', encoding='utf-8') as f:
            json.dump(self.memory, f, indent=4, ensure_ascii=False)

    def get_contact_memory(self, contact_name):
        """
        Retrieves the specific history for a family member (e.g., Mother or Brother).
        If we've never talked to them before, it returns a new empty profile.
        """
        # Look for the contact in our dictionary. If not found, use a default empty structure.
        return self.memory["contacts"].get(contact_name, {
            "last_interaction": None,
            "conversations": [],
            "concerns": []
        })

    def update_interaction(self, contact_name, message, agent_response):
        """
        Saves a new message and the AI's response to the history. 
        It also makes sure the history doesn't grow too large.
        """
        # If this is a new person, create their profile in the memory first
        if contact_name not in self.memory["contacts"]:
            self.memory["contacts"][contact_name] = {
                "last_interaction": None,
                "conversations": [],
                "concerns": []
            }
        
        contact_data = self.memory["contacts"][contact_name]
        # Update the time of the latest message for tracking
        contact_data["last_interaction"] = datetime.now().isoformat()
        
        # Add the new message and reply to the 'conversations' list
        contact_data["conversations"].append({
            "timestamp": datetime.now().isoformat(),
            "user": message,
            "agent": agent_response
        })
        
        # Optimization: Only keep the last 10 messages. 
        # This keeps the AI focused on the most recent part of the talk and saves memory.
        if len(contact_data["conversations"]) > 10:
            contact_data["conversations"] = contact_data["conversations"][-10:]
            
        # Immediately save the updated memory to the 'memory.json' file
        self._save_memory()

    def add_concern(self, contact_name, concern):
        """
        Special feature to track specific important things a family member mentions.
        For example: "My knee hurts" or "I have a doctor's appointment tomorrow."
        """
        if contact_name in self.memory["contacts"]:
            # If we don't already have this specific concern recorded, add it
            if concern not in self.memory["contacts"][contact_name]["concerns"]:
                self.memory["contacts"][contact_name]["concerns"].append(concern)
                # Save the new information permanently
                self._save_memory()

    def get_recent_context(self, contact_name):
        """
        Converts the last 10 stored messages into a single text block.
        This block is sent to the AI so it 'knows' what was said before.
        """
        # Fetch the stored messages for this person
        data = self.get_contact_memory(contact_name)
        context = ""
        # Loop through each stored exchange and format it as a string
        for conv in data["conversations"]:
            context += f"Message: {conv['user']}\nReply: {conv['agent']}\n"
        # Return the final string (e.g., "Message: hi\nReply: hello\n...")
        return context
