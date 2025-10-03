
import re
import random
from datetime import datetime

def token(text: str):
    text = text.lower()
    text = re.sub(r"[^\w\s\?]", "", text)
    return text.split()

def contain(tokens, keywords):
    return any(k in tokens for k in keywords)

greetings = ["hi", "hello", "hey", "yo", "greetings"]
greeting_replies = ["Hello!", "Hi there!", "Hey! How can I help?", "Hi 👋"]

farewells = ["bye", "goodbye", "see you", "quit", "exit"]
farewell_replies = ["Goodbye! 👋", "See you later!", "Take care!"]

howareyou_replies = [
    "I'm a program, so I don't have feelings, but I'm here to help!",
    "All systems go! How can I help you today?",
]

smalltalk_questions = {
    "how_are_you": (["how", "are", "you"], howareyou_replies),
    "what_time": (["time", "what", "current"], None),
    "name": (["your", "name"], ["I am ChatPy — a simple rule-based chatbot."]),
}

help_text = """
I can:
 - greet you (say "hi", "hello")
 - tell the time ("what time is it?")
 - respond to small talk ("how are you?")
 - resize images (type: "resize images" - example task trigger)
 - exit (type "bye" or "exit")
"""

def generate_response(user_input: str):
    tokens = token(user_input)


    if contain(tokens, farewells):
        return random.choice(farewell_replies), True

    if contain(tokens, greetings):
        return random.choice(greeting_replies), False

    if "help" in tokens or "options" in tokens:
        return help_text.strip(), False

    if contain(tokens, smalltalk_questions["name"][0]):
        return random.choice(smalltalk_questions["name"][1]), False

    if contain(tokens, smalltalk_questions["how_are_you"][0]):
        return random.choice(smalltalk_questions["how_are_you"][1]), False

    if "time" in tokens or re.search(r"\bwhat(('| )?s| is)? the time\b", user_input.lower()):
        now = datetime.now().strftime("%H:%M:%S")
        return f"The current time is {now}.", False

    if "resize" in tokens and "image" in tokens:
        return ("I can resize images for you. "
                "Place images in an 'images/' folder and run the resize script. "
                "Do you want an example command? (yes/no)"), False

    if "thank" in tokens:
        return "You're welcome! 😊", False


    if user_input.strip().endswith("?"):
        return ("That's a good question! I don't have a built-in answer for that, "
                "but I can try to help if you rephrase or ask something simpler."), False


    return ("Sorry, I didn't understand that. Try 'help' to see what I can do."), False


def chat_loop():
    print("ChatPy — Rule-based Chatbot (type 'help' for options, 'exit' to quit)\n")
    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting. Bye!")
            break

        if not user_input:
            print("Bot: Please type something or 'help' for options.")
            continue

        reply, should_exit = generate_response(user_input)
        print(f"Bot: {reply}")

        if should_exit:
            break

if __name__ == "__main__":
    chat_loop()

