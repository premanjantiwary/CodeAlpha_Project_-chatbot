import random
from datetime import datetime

# simple rule based chatbot, nothing fancy
# matching is based on keywords found in the user's message

responses = {
    "hello": ["Hi there!", "Hello!", "Hey, how can I help you?"],
    "hi": ["Hi there!", "Hello!", "Hey, how can I help you?"],
    "how are you": ["I'm fine, thanks! How about you?", "Doing good, thanks for asking!"],
    "your name": ["I'm a simple chatbot built in Python.", "Just call me ChatBot :)"],
    "time": [],  # handled separately below since it needs the actual time
    "joke": [
        "Why do programmers prefer dark mode? Because light attracts bugs.",
        "Why did the function break up with the loop? It needed space.",
        "I would tell you a UDP joke, but you might not get it."
    ],
    "bye": ["Goodbye!", "See you later!", "Bye, take care!"],
    "thank": ["You're welcome!", "No problem!", "Anytime!"]
}

default_responses = [
    "I'm not sure I understand. Can you rephrase that?",
    "Sorry, I didn't get that. Try asking something else.",
    "Hmm, I don't have an answer for that one."
]


def get_response(user_input):
    text = user_input.lower()

    if "time" in text:
        now = datetime.now().strftime("%H:%M")
        return f"It's currently {now} on my end."

    for keyword, options in responses.items():
        if keyword in text and options:
            return random.choice(options)

    return random.choice(default_responses)


def chat():
    print("ChatBot: Hi! Type 'bye' to end the chat.")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if "bye" in user_input.lower():
            print("ChatBot:", random.choice(responses["bye"]))
            break

        reply = get_response(user_input)
        print("ChatBot:", reply)


if __name__ == "__main__":
    chat()
