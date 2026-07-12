# Basic Chatbot

Basic Chatbot is a beginner-friendly Python console application that responds to simple user messages.

## Features

- Uses only the Python standard library
- Accepts user input continuously
- Ignores uppercase and lowercase differences
- Responds to common messages such as:
  - `hello`
  - `hi`
  - `how are you`
  - `your name`
  - `what can you do`
  - `thanks`
  - `bye`
- Politely handles unknown input
- Stops only when the user types `bye`

## Folder Structure

```text
basic-chatbot/
├── basic_chatbot/
│   ├── __init__.py
│   └── main.py
├── README.md
└── requirements.txt
```

## Requirements

Python 3 is required. No external libraries are needed.

## How to Run

From the `basic-chatbot` folder, run:

```bash
python -m basic_chatbot.main
```

On some systems, you may need to use:

```bash
python3 -m basic_chatbot.main
```

## Example

```text
Welcome to Basic Chatbot!
Type something to begin. Type 'bye' to exit.

You: hello
Bot: Hello! Nice to meet you.
You: what can you do
Bot: I can reply to simple greetings and basic questions. Try saying hello, hi, thanks, or bye.
You: bye
Bot: Goodbye! Have a great day.
```

