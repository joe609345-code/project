print("Chatbot: Hello! I am your chatbot. Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Chatbot: Hello! How can I help you?")

    elif "name" in user:
        print("Chatbot: I am a simple Python chatbot.")

    elif "how are you" in user:
        print("Chatbot: I am fine. Thanks for asking!")

    elif "time" in user:
        import datetime
        now = datetime.datetime.now()
        print("Chatbot: Current time is", now.strftime("%H:%M:%S"))

    elif user == "bye":
        print("Chatbot: Goodbye! Have a nice day.")
        break

    else:
        print("Chatbot: Sorry, I don't understand that.")
