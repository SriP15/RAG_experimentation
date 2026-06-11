import anthropic

client = anthropic.Anthropic()

SYSTEM = """You are a concise data science interview coach.
Give sharp, direct answers. No fluff."""

history = []

def chat(user_message):
    history.append({"role": "user", "content": user_message})

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=300,
        system=SYSTEM,
        messages=history
    )

    reply = response.content[0].text
    history.append({"role": "assistant", "content": reply})
    return reply

turns = [
    "What's the difference between DiD and synthetic control?",
    "Give me a follow-up interview question on that.",
    "What's the ideal answer to that follow-up?",
]

for turn in turns:
    print(f"\nYou: {turn}")
    print(f"Coach: {chat(turn)}")
    print(f"[History length: {len(history)} messages]")
