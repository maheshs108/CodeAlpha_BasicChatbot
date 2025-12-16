# basic_chatbot.py
# Simple rule-based chatbot

def get_response(user_input):
    text = user_input.strip().lower()

    if text in ("hello", "hi", "hey"):
        return "Hi! 😊 How can I help you today?"
    elif text in ("how are you", "how are you?", "how r u", "how are you doing"):
        return "I'm fine, thanks! 🤖 How are you?"
    elif text in ("bye", "goodbye", "see you", "exit"):
        return "Goodbye! 👋 Have a nice day."
    elif "your name" in text:
        return "I'm a simple Python chatbot created by you for the CodeAlpha internship."
    else:
        return "Sorry, I don't understand that yet. Try saying 'hello', 'how are you', or 'bye'."


def chat():
    print("💬 Welcome to the Basic Chatbot!")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Bot:", response)

        if user_input.strip().lower() in ("bye", "goodbye", "see you", "exit"):
            break

    print("Chat ended.")


if __name__ == "__main__":
    chat()
