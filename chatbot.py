# BASIC CHATBOT USING PYTHON

def chatbot_response(user_input):

    user_input = user_input.lower().strip()

    if user_input == "hello":
        return "Hello! How can I help you?"

    elif user_input == "hi":
        return "Hi! Nice to meet you."

    elif user_input == "how are you":
        return "I am fine! Thank you."

    elif user_input == "what is your name":
        return "I am a Python chatbot."

    elif user_input == "what can you do":
        return "I can respond to simple messages."

    elif user_input == "bye":
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand that message."


print("================================")
print("       BASIC CHATBOT")
print("================================")
print("Type 'bye' to exit the chatbot.")

while True:

    user_message = input("\nYou: ")

    response = chatbot_response(user_message)

    print("Bot:", response)

    if user_message.lower().strip() == "bye":
        break

print("\nChatbot closed. Thank you!")
