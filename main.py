from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq()

def get_system_context():
    cwd = os.getcwd()
    files = os.listdir(cwd)
    file_list = "\n".join(files)
    
    return f"""You are a helpful CLI assistant.
The user is currently in this directory: {cwd}
Files and folders in this directory:
{file_list}

When the user asks about files or folders, use this context to help them.
Keep responses concise and useful for a terminal environment."""

conversation_history = []

print("AI CLI Tool - type 'exit' to quit\n")
print(f"Current directory: {os.getcwd()}\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "exit":
        break

    conversation_history.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": get_system_context()}
        ] + conversation_history
    )

    assistant_message = response.choices[0].message.content
    
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })

    print(f"\nAssistant: {assistant_message}\n")