"""A beginner-friendly console chatbot application.

This module uses only the Python standard library. It keeps the chatbot logic
small and readable so beginners can follow how input is processed and how
responses are selected.
"""


def show_welcome_message():
    """Display the chatbot welcome message."""
    print("Welcome to Basic Chatbot!")
    print("Type something to begin. Type 'bye' to exit.")
    print()


def normalize_user_input(user_input):
    """Return user input in a consistent format for matching."""
    return user_input.strip().lower()


def get_response(message):
    """Return a chatbot response for a normalized user message."""
    responses = {
        "hello": "Hello! Nice to meet you.",
        "hi": "Hi there! How can I help you today?",
        "how are you": "I'm doing well, thank you for asking!",
        "your name": "My name is Basic Chatbot.",
        "what can you do": (
            "I can reply to simple greetings and basic questions. "
            "Try saying hello, hi, thanks, or bye."
        ),
        "thanks": "You're welcome!",
        "bye": "Goodbye! Have a great day.",
    }

    return responses.get(
        message,
        "I'm sorry, I don't understand that yet. Please try another message.",
    )


def run_chatbot():
    """Run the chatbot until the user types 'bye'."""
    show_welcome_message()

    while True:
        user_input = input("You: ")
        message = normalize_user_input(user_input)
        response = get_response(message)

        print(f"Bot: {response}")

        if message == "bye":
            break


def main():
    """Start the Basic Chatbot application."""
    run_chatbot()


if __name__ == "__main__":
    main()

