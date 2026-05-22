# Simple Rule-Based Chatbot

# Knowledge Base
knowledge_base = {
    "hello": "Hi there!",
    "how are you": "I am doing great.",
    "what is your name": "I am a Python chatbot.",
    "bye": "Goodbye!",
    "help": "You can ask simple questions.",
    "who made you": "I was created using Python."
}

print("Chatbot Started!")
print("Type 'exit' to quit.\n")

# Continuous Loop
while True:

    # Take input
    user_input = input("You: ")

    # Sanitization
    user_input = user_input.lower().strip()

    # Exit Strategy
    if user_input == "exit":
        print("Bot: Goodbye!")
        break

    # Response Handling
    response = knowledge_base.get(
        user_input,
        "Bot: Sorry, I don't understand that."
    )

    print(response)