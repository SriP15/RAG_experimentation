import anthropic

client = anthropic.Anthropic()

SYSTEM = """You are a statistics tutor for a UCLA grad student.
When answering questions, always:
1. Give the direct answer first
2. Explain the intuition in one sentence
3. Give a real-world data science example
Keep responses under 150 words."""

# Other system prompts to try:
# SYSTEM = "Answer only in bullet points. Be brutally concise."
# SYSTEM = "You are skeptical of everything. Always ask what could go wrong."
# SYSTEM = "Explain like the user is a smart 10-year-old."

question = "What is the difference between correlation and causation?"

response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=300,
    system=SYSTEM,
    messages=[
        {"role": "user", "content": question}
    ]
)

print(f"SYSTEM: {SYSTEM[:60]}...\n")
print(response.content[0].text)
