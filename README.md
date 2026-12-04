# Responsible Friend and Lover Agent

A small, terminal-based AI companion built with Python and OpenRouter. It keeps conversation history in memory for the current run only; it does not persist chats to disk.

## Important: add your existing system prompt

The repository did not contain `system_prompt.txt` when inspected. The provided file is therefore only a placeholder. Before running the app, replace its placeholder with the complete contents of your own `system_prompt.txt`, unchanged. The application reads that file as-is and will not start while the placeholder remains. No personality instructions or replacement safety rules have been invented here.

## Requirements

- Python 3.10 or newer
- An OpenRouter API key
- An OpenRouter model identifier

## Setup

1. Clone the repository and enter its folder.
2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # macOS/Linux
   source .venv/bin/activate
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root (or copy `.env.example`) and set your credentials/configuration:

   ```dotenv
   OPENROUTER_API_KEY=your_key_here
   OPENROUTER_MODEL=your_openrouter_model_id
   ```

   Never commit `.env` or paste an API key into source code. `.gitignore` excludes it.

5. Replace the placeholder in `system_prompt.txt` with your own complete prompt, preserving all of its instructions and safety rules.
6. Start the chat:

   ```bash
   python main.py
   ```

Type `/exit` or `/quit` to end the conversation. `Ctrl+C` also exits safely.

## Files

- `main.py` — loads environment settings and the prompt, then runs the terminal chat loop.
- `agent/chatbot.py` — sends the system prompt and conversation history to OpenRouter and handles API/network errors.
- `agent/memory.py` — stores user/assistant turns for the current session in memory.
- `system_prompt.txt` — your complete personality and behavioral instructions; paste in your existing prompt unchanged.
- `.env.example` — names the required configuration variables without containing credentials.
- `.gitignore` — excludes local secrets, virtual environments, and Python cache files.
- `requirements.txt` — Python package dependencies.

Conversation history is cleared when the process exits. The app does not save it to a file.
