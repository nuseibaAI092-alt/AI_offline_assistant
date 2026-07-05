# ai_chat_v1.py – First AI chat using Ollama
import ollama
# 2. Define the main chat function

def ai_chat():
    print("===== AI Chatbot Started (v1) =====")
    print("Type 'Exit' to quit the program\n")
    
    # 3. Create an empty list to store the entire conversation history
    #    This is the secret sauce for "continuous conversation"
    
    messages = []
    
    # 4. Start an infinite loop to keep the program running
    
    while True:
        # 5. Wait for the user to type something
        user_input = input("You: ")
        
        # 6. If the user types 'Exit', break the loop and end the program
        if user_input.lower() == "Exit":
            print("AI: Goodbye!")
            break
        
        # 7. Add the user's message to the history
        messages.append({
            "role": "user",
            "content": user_input
        })
        
        # 8. Call the local Large Language Model!
        #    We send the ENTIRE `messages` history, so the AI remembers the context.
        
        response = ollama.chat(
            model = "llama3.2:1b", 
            messages= messages
        )
        
        # 9. Extract the AI's reply from the returned response
        ai_reply = response["message"]["content"]
        print(f"AI: {ai_reply}\n")
        
        # 10. Finally, add the AI's reply to the history as well.
        #      This ensures the AI knows what it said previously in the next turn.
        messages.append({
            "role": "assistant",
            "content": ai_reply
        })
        
        # 11. Standard Python practice: only run the function if this file is executed directly
if __name__ == "__main__":
    ai_chat()
        
        









