"""Lead-generation chatbot — terminal entry point."""

import sys

from agent.log_setup import setup_logging
from agent.loop import run_chat

# Make non-ASCII (company names etc.) safe on the Windows console
sys.stdout.reconfigure(encoding="utf-8")

setup_logging()  # INFO logs (queries, tool calls) terminal mein dikhao

# The terminal chat uses a fixed thread -> remembered across restarts on the sqlite backend
THREAD_ID = "terminal"


def main():
    print("Lead-gen chatbot. Type 'exit' to quit.\n")
    while True:
        user_message = input("You: ").strip()
        if user_message.lower() in {"exit", "quit"}:
            print("Bye!")
            break
        if not user_message:
            continue
        try:
            answer = run_chat(user_message, THREAD_ID)
            print(f"\nBot: {answer}\n")
        except Exception as e:
            print(f"\n[Error] {e}\n")


if __name__ == "__main__":
    main()
