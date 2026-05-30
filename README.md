# Simple Rule-Based Chatbot

A basic rule-based chatbot built in Python using a dictionary as a knowledge base. The chatbot responds to predefined user inputs and demonstrates fundamental concepts of conversational AI, including input handling, text sanitization, response retrieval, and loop control.

## Features

* Responds to predefined questions and greetings.
* Case-insensitive input handling.
* Removes extra spaces from user input.
* Continuous conversation loop.
* Exit command to terminate the chatbot.
* Simple and beginner-friendly implementation.

## Knowledge Base

The chatbot currently supports the following queries:

| User Input        | Response                      |
| ----------------- | ----------------------------- |
| hello             | Hi there!                     |
| how are you       | I am doing great.             |
| what is your name | I am a Python chatbot.        |
| bye               | Goodbye!                      |
| help              | You can ask simple questions. |
| who made you      | I was created using Python.   |

If the user's input is not found in the knowledge base, the chatbot returns:

```
Sorry, I don't understand that.
```

## Requirements

* Python 3.x

No external libraries are required.

## How to Run

1. Save the code in a file named `chatbot.py`.
2. Open a terminal or command prompt.
3. Navigate to the project directory.
4. Run the program:

```bash
python chatbot.py
```

## Example Output

```text
Chatbot Started!
Type 'exit' to quit.

You: hello
Hi there!

You: what is your name
I am a Python chatbot.

You: help
You can ask simple questions.

You: exit
Bot: Goodbye!
```

## Concepts Demonstrated

* Python Dictionaries
* Infinite Loops (`while True`)
* User Input Handling
* String Manipulation (`lower()`, `strip()`)
* Conditional Statements
* Dictionary Lookup using `get()`
* Basic Chatbot Design

## Future Improvements

* Add more questions and responses.
* Implement keyword-based matching.
* Store conversations in a file.
* Add Natural Language Processing (NLP).
* Integrate speech recognition and text-to-speech.
* Develop a graphical user interface (GUI).

## Author

Created as a beginner Python chatbot project for learning the fundamentals of conversational AI and rule-based systems.

