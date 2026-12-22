# SQL AI Assistant

A natural-language SQL assistant for task management, built with Streamlit, LangChain, Groq, SQLite, and Vericto.

The app converts chat requests such as "Show my completed tasks" or "Create a task to prepare the presentation" into SQL operations for the local `tasks` table.

## Features

- Natural-language create, read, update, and delete operations
- SQLite database stored locally in `database.db`
- Groq-hosted GPT-OSS-20B language model
- SQL validation through the Vericto integration
- Streamlit chat interface with persistent chat history during a session
- Local task data support for `pending`, `in_progress`, and `completed` statuses

## Prerequisites

- Python 3.10 or later
- Node.js and npm, or Homebrew on macOS
- A Groq API key

## Vericto CLI: Offline Quickstart

The Vericto CLI is required because it provides the SQL engine used by the app. It works offline and does not require a Vericto account.

The CLI package is not downloaded at runtime; install it once on your machine:

```bash
npm i -g @vericto/vericto-cli
# macOS alternative:
# brew install vericto/tap/vericto

vericto --version
```

The reported version must be 2.1.0 or later.

> The Vericto CLI and offline SQL engine do not require a Vericto account. Groq API access is separate and requires a Groq API key.

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/XSamXDev/sql-ai-agent.git
cd sql-ai-agent
```

Create and activate a virtual environment:

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the Python dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Configure the Groq API key:

```bash
# macOS/Linux
cp .env.example .env

# Windows PowerShell
Copy-Item .env.example .env
```

Open `.env` and replace the placeholder value:

```dotenv
GROQ_API_KEY="YOUR_GROQ_API_KEY"
```

## Run the App

Start the Streamlit server:

```bash
streamlit run app.py
```

Open the local URL displayed by Streamlit, usually `http://localhost:8501`.

## Example Questions

Try prompts such as:

- Show me all tasks.
- Add a task called Prepare presentation.
- Mark task 3 as completed.
- Show all pending tasks.
- Find tasks related to Python.
- How many tasks are completed?
- Delete task 4.

## Database

The app uses `database.db`, a local SQLite database. The main table is:

```sql
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NOT NULL,
    description TEXT,
    status TEXT CHECK(status IN ('pending','in_progress','completed')) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

The agent is restricted to the `tasks` table and requires a `WHERE` clause for update and delete operations. Destructive operations should only run after explicit confirmation.

## Environment Variables

| Variable | Required | Description |
| --- | --- | --- |
| `GROQ_API_KEY` | Yes | API key used by LangChain to call the Groq model |

## Project Structure

```text
app.py           Streamlit UI and SQL agent setup
config.py        Environment loading and system prompt
database.db      Local SQLite task database
.env.example     Example environment configuration
requirements.txt Python dependencies
```

## Troubleshooting

### `vericto` is not recognized

Install the CLI again and verify Node.js/npm is available:

```bash
npm i -g @vericto/vericto-cli
vericto --version
```

You need Vericto CLI 2.1.0 or later.

### Groq authentication error

Verify that `.env` exists in the project root and contains a valid `GROQ_API_KEY`. Restart Streamlit after changing the file.

### Streamlit cannot find a module

Make sure the virtual environment is activated, then reinstall dependencies:

```bash
python -m pip install -r requirements.txt
```
