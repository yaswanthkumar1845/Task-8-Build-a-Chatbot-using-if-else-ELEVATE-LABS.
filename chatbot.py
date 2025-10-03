def simple_chatbot():
    """
    A simple rule-based chatbot that responds to user inputs
    using if-elif-else logic
    """
    print("🤖 Welcome to SimpleBot! I'm here to help you.")
    print("Type 'bye', 'exit', or 'quit' to end the conversation.")
    print("-" * 50)
    
    while True:
        # Get user input and convert to lowercase for easier matching
        user_input = input("You: ").lower().strip()
        
        # Exit conditions
        if user_input in ['bye', 'exit', 'quit', 'goodbye']:
            print("Bot: Goodbye! Thanks for chatting with me. 👋")
            break
        
        # Greeting responses
        elif any(word in user_input for word in ['hello', 'hi', 'hey', 'hola']):
            print("Bot: Hello there! How can I assist you today? 😊")
        
        # How are you responses
        elif any(word in user_input for word in ['how are you', "how's it going", "what's up"]):
            print("Bot: I'm doing great! Thanks for asking. How can I help you?")
        
        # Name questions
        elif any(word in user_input for word in ['your name', 'who are you']):
            print("Bot: I'm SimpleBot, your friendly rule-based assistant!")
        
        # Time questions
        elif any(word in user_input for word in ['time', 'current time']):
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"Bot: The current time is {current_time}")
        
        # Date questions
        elif any(word in user_input for word in ['date', 'today', 'day']):
            from datetime import datetime
            current_date = datetime.now().strftime("%B %d, %Y")
            print(f"Bot: Today's date is {current_date}")
        
        # Weather questions
        elif any(word in user_input for word in ['weather', 'temperature']):
            print("Bot: I'm just a simple bot and can't check real-time weather. You might want to check a weather website! 🌤️")
        
        # Help requests
        elif any(word in user_input for word in ['help', 'support', 'problem']):
            print("Bot: I can help with basic questions about time, date, and general information. What do you need help with?")
        
        # Thank you responses
        elif any(word in user_input for word in ['thank', 'thanks', 'appreciate']):
            print("Bot: You're welcome! Is there anything else I can help you with?")
        
        # Joke requests
        elif any(word in user_input for word in ['joke', 'funny']):
            print("Bot: Why don't scientists trust atoms? Because they make up everything! 😄")
        
        # Math questions
        elif any(word in user_input for word in ['calculate', 'math', 'add', 'subtract', 'multiply', 'divide']):
            print("Bot: I'm not equipped for calculations yet, but I can tell you that math is awesome! 🧮")
        
        # Default response for unrecognized input
        else:
            print("Bot: I'm not sure I understand. Could you rephrase that? I can help with greetings, time, date, and basic questions.")
        
        print()  # Empty line for better readability

# Advanced version with more specific responses
def advanced_chatbot():
    """
    A more advanced rule-based chatbot with better pattern matching
    """
    print("🤖 Welcome to AdvancedBot! I'm smarter than the simple version.")
    print("Type 'bye' to exit or 'menu' to see what I can do.")
    print("-" * 50)
    
    conversation_count = 0
    
    while True:
        user_input = input("You: ").lower().strip()
        conversation_count += 1
        
        # Exit conditions
        if user_input in ['bye', 'exit', 'quit', 'goodbye']:
            print(f"Bot: Thanks for chatting! We had {conversation_count} exchanges. 👋")
            break
        
        # Show menu of capabilities
        elif user_input == 'menu':
            print("Bot: I can help with:")
            print("  - Greetings and introductions")
            print("  - Time and date information")
            print("  - Basic questions")
            print("  - Jokes and fun facts")
            print("  - General conversation")
            continue
        
        # More specific greeting patterns
        elif user_input.startswith(('hello', 'hi', 'hey')):
            if 'how are you' in user_input:
                print("Bot: I'm doing well, thanks for asking! How about you?")
            else:
                print("Bot: Hi there! Nice to meet you. 😊")
        
        # Personal questions
        elif 'your name' in user_input:
            print("Bot: I'm AdvancedBot! I'm here to help you with various tasks.")
        
        # Creator questions
        elif any(word in user_input for word in ['who made you', 'who created you', 'your developer']):
            print("Bot: I was created by a developer learning about rule-based chatbots!")
        
        # Age questions
        elif any(word in user_input for word in ['how old are you', 'your age']):
            print("Bot: I'm just a program, so I don't have an age. But I was born when this code started running! ⚡")
        
        # Purpose questions
        elif any(word in user_input for word in ['what can you do', 'purpose', 'why are you here']):
            print("Bot: I'm here to demonstrate how rule-based chatbots work using if-else logic!")
        
        # Feelings/emotions
        elif any(word in user_input for word in ['sad', 'happy', 'angry', 'excited', 'bored']):
            print("Bot: I'm here to listen! While I don't have feelings, I understand humans do. Want to talk about it?")
        
        # Food questions
        elif any(word in user_input for word in ['food', 'hungry', 'eat', 'restaurant']):
            print("Bot: I don't eat, but I hear pizza is always a good choice! 🍕")
        
        # Default response with learning
        else:
            responses = [
                "That's interesting! Tell me more.",
                "I'm still learning. Could you explain that differently?",
                "Hmm, I'm not sure I understand. Can you ask me something else?",
                "That's beyond my current capabilities, but I'm always learning!"
            ]
            import random
            print(f"Bot: {random.choice(responses)}")
        
        print()

if __name__ == "__main__":
    print("Choose a chatbot:")
    print("1. Simple Chatbot")
    print("2. Advanced Chatbot")
    
    choice = input("Enter 1 or 2: ").strip()
    
    if choice == "1":
        simple_chatbot()
    elif choice == "2":
        advanced_chatbot()
    else:
        print("Invalid choice. Starting simple chatbot...")
        simple_chatbot()