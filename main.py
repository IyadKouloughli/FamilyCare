import sys
from src.core.brain import Brain
from src.utils.humanizer import Humanizer

def main():
    print("--- FamilyCare AI Agent CLI (Test Mode) ---")
    print("Priority Contacts: Mother, Father, Brother, Sister")
    print("Type 'exit' to quit.")
    
    brain = Brain()
    humanizer = Humanizer()

    while True:
        try:
            contact = input("\n[Incoming From]: ").strip()
            if contact.lower() == 'exit':
                break
            
            message = input(f"[{contact}]: ").strip()
            if not message:
                continue

            # Process through the brain
            result = brain.process_incoming_message(contact, message)

            if result and result["action"] == "reply":
                if result.get("delay_recommended"):
                    humanizer.apply_delay()
                
                print(f"\n[Agent Reply to {contact}]: {result['reply']}")
            
            elif result and result["action"] == "escalate":
                print("\n[SYSTEM]: Escalation triggered. No auto-reply sent.")

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
