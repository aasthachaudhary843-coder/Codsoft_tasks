# TASK 1 (CHATBOT)                                                                                                                                                                                                                                         import re
import sys
import random

class RuleBasedChatbot:
    def __init__(self):
        # Define matching rules using regular expressions paired with potential responses
        self.rules = {
            r'\b(hi|hello|hey|hola)\b': [
                "Hello! How can I help you today?",
                "Hey there! What's on your mind?",
                "Hi! How can I assist you?"
            ],
            r'\b(how are you|how\'s it going|how do you do)\b': [
                "I'm doing great, thank you for asking! How are you?",
                "I'm just a bundle of code, but I'm functioning perfectly! How about yourself?",
                "All systems operational! How can I make your day easier?"
            ],
            r'\b(what is your name|who are you)\b': [
                "I am a rule-based AI chatbot designed to assist you.",
                "You can call me Assistant. I'm here to help!",
                "I'm an AI companion built to chat with you."
            ],
            r'\b(help|commands|what can you do)\b': [
                "I can answer basic greetings, tell you my name, talk about the weather, or just have a simple chat! Type 'exit' to leave.",
                "I'm here to demonstrate basic natural language understanding. Try asking me my name or how I'm doing!"
            ],
            r'\b(weather|is it raining|temperature)\b': [
                "I don't have real-time internet access right now, but I hope it's sunny wherever you are!",
                "The weather inside this terminal is a comfortable 72°F. Outside, you might want to check a window!"
            ],
            r'\b(bye|goodbye|exit|quit)\b': [
                "Goodbye! Have a wonderful day!",
                "See you later! Thanks for chatting.",
                "Bye! Take care."
            ]
        }

    def match_intent(self, user_input):
        """Scan through rules to find a matching regex pattern."""
        # Normalize input to lowercase to make matching case-insensitive
        user_input = user_input.lower().strip()
        
        for pattern, responses in self.rules.items():
            if re.search(pattern, user_input):
                return responses
        return None

    def start_chat(self):
        """Main conversation loop."""
        print("==================================================")
        print("   Rule-Based AI Chatbot initialized successfully   ")
        print("        (Type 'bye' or 'exit' to quit)            ")
        print("==================================================\n")
        
        # Initial greeting
        print("Chatbot: Hello! I am ready. Ask me anything or say hello.")
        
        while True:
            try:
                user_input = input("You: ")
            except (KeyboardInterrupt, EOFError):
                print("\nChatbot: Exiting conversation cleanly. Goodbye!")
                break
                
            # Direct check for exit intent to break the loop early
            if user_input.lower().strip() in ['exit', 'quit', 'bye', 'goodbye']:
                responses = self.match_intent(user_input)
                print(f"Chatbot: {random.choice(responses)}")
                break
                
            # Process response
            responses = self.match_intent(user_input)
            
            if responses:
                # Select a random response from the matching intent list for natural variety
                print(f"Chatbot: {random.choice(responses)}")
            else:
                # Default fallback response if no rules match
                print("Chatbot: I'm not sure I understand that completely. Could you try rephrasing? (Type 'help' for things you can ask me).")

if __name__ == "__main__":
    bot = RuleBasedChatbot()
    bot.start_chat()