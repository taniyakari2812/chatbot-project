import datetime

def chatbot():
    print("🤖 Advanced Chatbot is running! Type 'exit' to stop.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "exit":
            print("Bot: Goodbye! 👋")
            break

        elif "hello" in user_input:
            print("Bot: Hello! How can I help you today?")

        elif "time" in user_input:
            now = datetime.datetime.now()
            print("Bot: Current time is", now.strftime("%H:%M:%S"))

        elif "name" in user_input:
            print("Bot: I am your AI chatbot built in Python 🤖")

        elif "help" in user_input:
            print("Bot: I can answer simple questions like time, name, greetings.")

        else:
            print("Bot: Sorry, I don't understand that yet. I am still learning!")

chatbot()