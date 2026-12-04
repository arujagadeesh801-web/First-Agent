"""Terminal entry point for the Responsible Friend and Lover Agent."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

from agent.chatbot import AgentError, Chatbot


BASE_DIR = Path(__file__).resolve().parent
PROMPT_PATH = BASE_DIR / "system_prompt.txt"
PLACEHOLDER = "PASTE_YOUR_EXISTING_SYSTEM_PROMPT_HERE"


def load_system_prompt() -> str:
    if not PROMPT_PATH.is_file():
        raise RuntimeError(f"Missing {PROMPT_PATH.name}. Add your complete existing prompt before starting.")
    prompt = PROMPT_PATH.read_text(encoding="utf-8").strip()
    if not prompt or PLACEHOLDER in prompt:
        raise RuntimeError(
            f"{PROMPT_PATH.name} is still a placeholder. Paste your complete existing prompt into it unchanged."
        )
    return prompt


def main() -> int:
    load_dotenv(dotenv_path=BASE_DIR / ".env")
    api_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    model = os.getenv("OPENROUTER_MODEL", "").strip()

    if not api_key or api_key == "your_key_here":
        print("Configuration error: set OPENROUTER_API_KEY in your .env file.")
        return 1
    if not model or model == "your_openrouter_model_id":
        print("Configuration error: set OPENROUTER_MODEL in your .env file.")
        return 1

    try:
        system_prompt = load_system_prompt()
    except (OSError, RuntimeError) as exc:
        print(f"Configuration error: {exc}")
        return 1

    chatbot = Chatbot(api_key=api_key, model=model, system_prompt=system_prompt)
    print("Responsible Friend and Lover Agent is ready. Type /exit or /quit to leave.")
    print("Conversation history is kept only until this process exits.")

    try:
        while True:
            try:
                user_text = input("\nYou: ").strip()
            except EOFError:
                print("\nGoodbye.")
                return 0

            if user_text.lower() in {"/exit", "/quit"}:
                print("Goodbye.")
                return 0
            if not user_text:
                continue

            try:
                print(f"\nAgent: {chatbot.reply(user_text)}")
            except AgentError as exc:
                print(f"\nSorry, I couldn't get a response. {exc}")
    except KeyboardInterrupt:
        print("\nGoodbye.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
