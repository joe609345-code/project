import random

# Responses dictionary
responses = {
    "hello": ["Hi there!", "Hello!", "Hey!"],
    "how are you": ["I'm good!", "Doing great!", "All good!"],
    "name": ["I'm your chatbot.", "Call me AI Bot!"],
    "bye": ["Goodbye!", "See you later!", "Bye!"],
    "python": ["Python is great for beginners!", "Are you learning Python?"],
    "ai": ["AI is the future!", "Machine learning is a part of AI."]
}

def get_response(user_input):
    user_input = user_input.lower()
    
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    
    return "I don't understand that. Can you rephrase?"

print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ")
    
    if "bye" in user.lower():
        print("Chatbot:", random.choice(responses["bye"]))
        break
    
    response = get_response(user)
    print("Chatbot:", response)
