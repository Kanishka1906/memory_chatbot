import os
from groq import Groq
api_key=os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)
model="llama-3.1-8b-instant"
temperature=0.7
max_tokens=100
token_budget=1000
sys_prompt="You are an intelligent, responsible and reasonable assistant who loves answering questions."

messages = [{"role": "system", "content": sys_prompt}]

def chat(user_input):
    """Send a message to the AI model and return the response."""
    messages.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": sys_prompt},
            {"role": "user", "content": user_input}
        ],
        temperature=temperature,
        max_tokens=max_tokens
    )

    reply = response.choices[0].message.content
    return reply

while True:
    user_input = input("You: ")
    if user_input.strip().lower() in {"exit", "quit"}:
        break

    answer = chat(user_input)
    print("Assistant:", answer)