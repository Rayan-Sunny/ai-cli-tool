from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq()

print("AI CLI Tool - type 'exit' to quit\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "exit":
        break

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )

    print(f"\nAssistant: {response.choices[0].message.content}\n")