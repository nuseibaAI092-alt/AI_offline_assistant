import ollama
from datetime import datetime
import random
import json

# Colors for better display
GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RESET = "\033[0m"

def ai_chat():
    print("========== AI Chatbot Started (v1.1) ==========")
    print("Type 'exit' to quit the program")
    print("Type '/time' for current time")
    print("Type '/date' for today's date")
    print("Type '/datetime' for both")
    print("Type '/joke' for a random joke")
    print("Type '/stats' for conversation stats")
    print("Type '/clear' to clear the conversation")
    print("Type '/save' to save chat history\n")
    
    # Load saved chat history if it exists
    messages = []
    try:
        with open("chat_history.json", "r") as f:
            # Check if file is empty before loading
            content = f.read().strip()
            if content:
                # If not empty, parse the JSON
                messages = json.loads(content)
                print("✅ Loaded previous conversation!\n")
            else:
                # If empty, start fresh
                print("⚠️ Chat history file is empty. Starting fresh.\n")
                raise FileNotFoundError  # This will trigger the except block
    except (FileNotFoundError, json.JSONDecodeError):
        # Start fresh with system prompt
        messages = [
            {
                "role": "system",
                "content": (
                    "You are a warm, helpful, and respectful AI assistant. "
                    "You give clear, concise, and accurate answers. "
                    "You are patient and encouraging with users."
                )
            }
        ]
    
    # Jokes list
    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "What do you call a fake noodle? An impasta!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "How many programmers does it take to change a light bulb? None—that's a hardware problem!"
    ]
    
    while True:
        user_input = input(f"{BLUE}You: {RESET}")
        
        if user_input.lower() == 'exit':
            print(f"{GREEN}AI: Goodbye! until next time🥰😊👋{RESET}")
            save_chat(messages)
            break
        
        # --- Handle Commands ---
        if user_input.startswith("/"):
            command = user_input[1:].lower()
            
            if command == "time":
                current_time = datetime.now().strftime("%H:%M")
                reply = f"🕒 The current time is {current_time}."
                
            elif command == "date":
                current_date = datetime.now().strftime("%d/%m/%Y")
                reply = f"📅 Today's date is {current_date}."
                
            elif command == "datetime":
                current_datetime = datetime.now().strftime(" date: %d/%m/%Y \n time: %H:%M")
                reply = f"📅🕒 The current date and time is {current_datetime}."
                
            elif command == "joke":
                reply = random.choice(jokes)
                
            elif command == "stats":
                user_messages = [m for m in messages if m["role"] == "user"]
                ai_messages = [m for m in messages if m["role"] == "assistant"]
                reply = f"📊 Stats: {len(user_messages)} user messages, {len(ai_messages)} AI messages. Total: {len(user_messages) + len(ai_messages)}"
                
            elif command == "clear":
                messages = messages[:1]
                reply = "🧹 Conversation cleared! Starting fresh."
                
            elif command == "save":
                save_chat(messages)
                continue
                
            else:
                reply = f"❌ Unknown command: '{user_input}'. Try /time, /date, /datetime, /joke, /stats, /clear, or /save."
            
            messages.append({"role": "user", "content": user_input})
            messages.append({"role": "assistant", "content": reply})
            
            print(f"{GREEN}AI: {reply}\n{RESET}")
            continue
        
        # --- Normal Chat ---
        messages.append({"role": "user", "content": user_input})
        
        response = ollama.chat(
            model="llama3.2:1b",
            messages=messages
        )
        
        ai_reply = response["message"]["content"]
        print(f"{GREEN}AI: {ai_reply}\n{RESET}")
        
        messages.append({"role": "assistant", "content": ai_reply})
        
        # Auto-save every 5 messages
        if len(messages) % 5 == 0:
            save_chat(messages)

def save_chat(messages):
    """Save chat history to a JSON file"""
    try:
        with open("chat_history.json", "w") as f:
            json.dump(messages, f, indent=2)
        print("💾 Chat history auto-saved!")
    except Exception as e:
        print(f"⚠️ Could not save: {e}")

if __name__ == "__main__":
    ai_chat()