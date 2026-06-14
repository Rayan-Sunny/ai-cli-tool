from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
brain = Groq()

def read_file(filename):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        return f"bruh '{filename}' doesn't exist"
    except Exception as e:
        return f"couldn't read it: {e}"

def where_am_i():
    location = os.getcwd()
    stuff_here = ", ".join(os.listdir(location))
    
    return f"you're a short CLI assistant. user is in: {location}. files: {stuff_here}. keep answers brief."

chat_history = []

print("yo, im your CLI assistant. type 'exit' to dip.")
print("tip: type 'read filename.txt' to read any file\n")
print(f"you're in: {os.getcwd()}\n")

while True:
    user_input = input("you: ")
    
    if user_input.lower() == "exit":
        print("aight peace")
        break

    if user_input.lower().startswith("read "):
        filename = user_input[5:].strip()
        content = read_file(filename)
        user_input = f"here's '{filename}':\n\n{content}\n\nsummarize what this file is about."

    chat_history.append({
        "role": "user",
        "content": user_input
    })

    response = brain.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": where_am_i()}
        ] + chat_history[-5:]  #only last 5 messages because its using way to many tokens
    )

    reply = response.choices[0].message.content
    
    chat_history.append({
        "role": "assistant",
        "content": reply
    })

    print(f"\nassistant: {reply}\n")