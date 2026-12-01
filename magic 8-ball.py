import random

# Custom response categories (funny, serious, motivational)
responses = {
    "funny": [
        "Yes, definitely... if your Wi-Fi cooperates!",
        "Ask again later, the 8-Ball is currently on a coffee break.",
        "No chance! Error 404: Luck not found.",
        "Yes, right after you clean your desk."
    ],
    "serious": [
        "Yes, definitely.",
        "Ask again later.",
        "No chance.",
        "Signs point to yes, with consistent effort."
    ],
    "motivational": [
        "Yes, definitely! Keep working hard and it will happen.",
        "Ask again later, and use the time to prepare your best.",
        "Not today, but every setback is a setup for a comeback.",
        "Yes! Believe in yourself and take the leap."
    ]
}

print("=== MAGIC 8-BALL ===")
print("Ask any yes/no question and let Python decide your fate!")
print("Type 'quit' anytime to exit.\n")

while True:
    question = input("Ask your question (or type 'quit'): ").strip()

    if question.lower() == "quit":
        print("Goodbye! Thanks for playing Magic 8-Ball.")
        break

    if question == "":
        print("Please enter a valid question or type 'quit'.\n")
        continue

    print("Choose a category: funny / serious / motivational")
    category = input("Category: ").strip().lower()

    if category not in responses:
        print("Invalid category selected. Defaulting to 'serious' mode.")
        category = "serious"

    answer = random.choice(responses[category])
    print(f"\nMagic 8-Ball says: {answer}\n")