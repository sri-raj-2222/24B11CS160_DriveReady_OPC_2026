
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq()

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    }
]

while True:

    prompt = input("You: ")

    if prompt.lower() == "exit":
        break

    messages.append({
        "role": "user",
        "content": prompt
    })

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages
    )

    answer = response.choices[0].message.content

    print("AI:", answer)

    messages.append({
        "role": "assistant",
        "content": answer
    })
    # print("Messages:", messages)
