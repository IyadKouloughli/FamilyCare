import random
import time

class Humanizer:
    @staticmethod
    def apply_delay(min_sec=120, max_sec=660):
        """Simulate human-like response delay."""
        delay = random.randint(min_sec, max_sec)
        print(f"Humanizer: Waiting {delay} seconds before sending...")
        # In a real app, this would be handled by a task queue or async sleep
        # time.sleep(delay) 
        pass 

    @staticmethod
    def add_typos(message: str, error_rate=0.02) -> str:
        """Randomly introduce a small typo to seem more human."""
        if len(message) < 10 or random.random() > 0.3: # Only 30% chance of typo
            return message

        chars = list(message)
        for i in range(len(chars)):
            if random.random() < error_rate:
                # Simple typo: swap with adjacent or omit
                if i > 0 and random.choice([True, False]):
                    chars[i], chars[i-1] = chars[i-1], chars[i]
                break # Only one typo per message usually
        
        return "".join(chars)

    @staticmethod
    def format_for_whatsapp(message: str) -> str:
        """Remove any AI-like artifacts or excessive formality."""
        # Ensure no quotes around the whole message
        message = message.strip('"').strip("'")
        return message
