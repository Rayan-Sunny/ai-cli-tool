from groq import Groq
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
import os
import subprocess
import datetime

load_dotenv()
brain = Groq()
console = Console()
caveman_mode = False

def read_file(filename):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        return f"bruh '{filename}' doesn't exist"
    except Exception as e:
        return f"couldn't read it: {e}"

def save_chat(chat_history):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"chat_{timestamp}.txt"
    with open(filename, "w") as f:
        for msg in chat_history:
            f.write(f"{msg['role'].upper()}: {msg['content']}\n\n")
    return filename

def run_command(command):
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout or result.stderr or "command ran but no output"
    except Exception as e:
        return f"couldn't run it: {e}"

def where_am_i():
    location = os.getcwd()
    stuff_here = ", ".join(os.listdir(location))
    style = "talk like caveman. short. no filler." if caveman_mode else "short CLI assistant. be brief."
    return f"{style} user in: {location}. files: {stuff_here}."

chat_history = []

console.print("\n[bold cyan]yo, im your CLI assistant[/bold cyan]")
console.print("[dim]commands: 'read file1, file2' | 'run command' | 'save' | 'clear' | 'caveman' | 'normal' | 'exit'[/dim]")
console.print(f"[dim]you're in: {os.getcwd()}[/dim]\n")

while True:
    user_input = input("you: ").strip()

    if not user_input:
        continue

    if user_input.lower() == "exit":
        console.print("[bold yellow]aight peace ✌️[/bold yellow]")
        break

    if user_input.lower() == "caveman":
        caveman_mode = True
        console.print("[bold red]🪨 ugh. caveman mode on. brain big. mouth small.[/bold red]\n")
        continue

    if user_input.lower() == "normal":
        caveman_mode = False
        console.print("[bold cyan]normal mode back[/bold cyan]\n")
        continue

    if user_input.lower() == "save":
        saved = save_chat(chat_history)
        console.print(f"[green]chat saved to {saved}[/green]\n")
        continue

    if user_input.lower() == "clear":
        os.system("cls")
        chat_history = []
        console.print("[dim]chat cleared 🧹[/dim]\n")
        continue

    if user_input.lower().startswith("read "):
        filenames = user_input[5:].strip().split(",")
        all_contents = ""
        for filename in filenames:
            filename = filename.strip()
            content = read_file(filename)
            all_contents += f"\n--- {filename} ---\n{content}\n"
        user_input = f"here are the files:\n{all_contents}\nsummarize what each file does."

    if user_input.lower().startswith("run "):
        command = user_input[4:].strip()
        output = run_command(command)
        user_input = f"i ran '{command}' and got:\n{output}\nexplain what happened."

    chat_history.append({
        "role": "user",
        "content": user_input
    })

    with console.status("[bold green]thinking...[/bold green]"):
        response = brain.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": where_am_i()}
            ] + chat_history[-5:]
        )

    reply = response.choices[0].message.content

    chat_history.append({
        "role": "assistant",
        "content": reply
    })

    console.print("\n[bold cyan]assistant:[/bold cyan]")
    console.print(Markdown(reply))
    print()