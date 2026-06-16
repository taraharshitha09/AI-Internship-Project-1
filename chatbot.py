print("Customer Service Chatbot")
print("Type 'bye' to exit")
while True:
    user = input("You: ").lower()
    if user == "hello" or user == "hi":
        print("Bot: Hello! How can I help you?")
    elif "price" in user:
        print("Bot: Please visit our website for pricing details.")
    elif "contact" in user:
        print("Bot: Contact us at support@example.com")
    elif user == "bye":
        print("Bot: Thank you! Have a nice day.")
        break
    else:
        print("Bot: Sorry, I don't understand.")