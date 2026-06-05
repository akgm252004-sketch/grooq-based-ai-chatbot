from groq import Groq

client = Groq(api_key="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")

MODEL = "llama-3.3-70b-versatile"
history = []

print("Groq Chatbot — type 'quit' to exit\n")

while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ("quit", "exit"):
        print("Goodbye!")
        break
    if not user_input:
        continue

    history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": "You are a helpful assistant."}] + history,
        max_tokens=1024,
    )

    reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": reply})
    print(f"\nBot: {reply}\n")