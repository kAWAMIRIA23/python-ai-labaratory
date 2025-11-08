# Simple Chatbot

print("Hello! I am ChatBot. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()
    
    if user_input == "hi" or user_input == "hello":
        print("ChatBot: Hello! How are you?")
    elif "how are you" in user_input:
        print("ChatBot: I'm just a program, but I'm doing great!")
    elif "name" in user_input:
        print("ChatBot: My name is ChatBot.")
    elif user_input == "bye":
        print("ChatBot: Goodbye! Have a nice day.")
        break
    else:
        print("ChatBot: Sorry, I don’t understand that.")
