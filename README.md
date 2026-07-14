# AI Commit Generator

AI Commit Generator is a Python-based automation tool that uses a local Large Language Model (LLM) through Ollama to automatically generate professional Git commit messages from staged code changes.

Instead of manually writing commit messages, the application analyzes the staged Git diff and produces a concise, meaningful commit message following software development best practices.

## Features

- 🤖 AI-generated Git commit messages
- 🐍 Built with Python
- 🦙 Uses Ollama with the Llama 3.2 model
- 📂 Reads staged Git changes automatically
- 💻 Runs completely locally (no paid API required)
- ⚡ Fast and easy to use

---

## Technologies Used

- Python 3
- Ollama
- Llama 3.2
- Git
- Requests

---

## Project Structure

```
ai-commit-generator/
│
├── generate_commit.py
├── sample.py
├── requirements.txt
├── README.md
├── .gitignore
└── venv/
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-commit-generator.git
cd ai-commit-generator
```

### Create a virtual environment

```bash
python3 -m venv venv
```

Activate it:

**Linux**

```bash
source venv/bin/activate
```

**Windows**

```powershell
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Install Ollama

Download and install Ollama:

https://ollama.com/download

Pull the Llama 3.2 model:

```bash
ollama pull llama3.2
```

---

## Usage

Stage your changes:

```bash
git add .
```

Run the application:

```bash
python generate_commit.py
```

Example output:

```text
Suggested Commit Message:

feat: add AI-powered commit message generator
```

---

## How It Works

1. The script reads the staged Git changes using `git diff --cached`.
2. The Git diff is sent to a locally running Llama 3.2 model through Ollama.
3. The AI analyzes the code changes.
4. A concise and professional Git commit message is generated.
5. The suggested commit message is displayed in the terminal for the developer to use.

---

## Example Workflow

```
Developer stages code
        │
        ▼
git add .
        │
        ▼
python generate_commit.py
        │
        ▼
Read Git diff
        │
        ▼
Send diff to Ollama
        │
        ▼
Llama 3.2 analyzes code
        │
        ▼
Generate professional commit message
        │
        ▼
Display result in terminal
```

---

## Benefits

- Reduces time spent writing commit messages.
- Produces more consistent Git history.
- Improves documentation of code changes.
- Demonstrates practical AI-assisted software development.
- Works completely offline using a local AI model.

---

## Future Improvements

- Automatically commit using the generated message.
- Generate Pull Request descriptions.
- Generate release notes from multiple commits.
- Support multiple local LLMs.
- GitHub Actions integration.
- Automatic README generation.

---

## Author

**Valentine Nyongesa**

AI Commit Generator demonstrates how local Large Language Models can be integrated into everyday software development workflows to automate repetitive tasks and improve developer productivity.
