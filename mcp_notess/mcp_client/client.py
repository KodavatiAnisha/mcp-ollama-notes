import requests
import subprocess

MCP_URL = "http://127.0.0.1:8000"


def ask_llm(prompt):
    result = subprocess.run(
        ["ollama", "run", "llama3", prompt],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore"
    )
    return result.stdout.strip()


def save_note(text):
    requests.post(
        f"{MCP_URL}/save",
        json={"content": text}
    )


def get_notes():
    response = requests.get(f"{MCP_URL}/get_all")
    return response.json()["notes"]


print("📝 Advanced Local LLM Note System")
print("Type 'new' to write multi-line note")
print("Type 'consolidate' to summarize")
print("Type 'exit' to stop\n")


while True:
    command = input("You: ")

    if command.lower() == "exit":
        break

    elif command.lower() == "new":
        print("\nStart writing your note (type END to finish):")

        lines = []
        while True:
            line = input()
            if line.strip().upper() == "END":
                break
            lines.append(line)

        full_note = "\n".join(lines)

        if full_note.strip() != "":
            save_note(full_note)
            print("Saved ✅\n")
        else:
            print("Empty note not saved.\n")

    elif command.lower() == "consolidate":
        notes = get_notes()

        if notes.strip() == "":
            print("No notes found.\n")
            continue

        print("\nGenerating summary using local LLM...\n")

        summary = ask_llm(
            f"Summarize and organize these notes clearly:\n\n{notes}"
        )

        print("📌 Consolidated Summary:\n")
        print(summary)
        print()

    else:
        print("Unknown command. Use 'new', 'consolidate', or 'exit'.\n")