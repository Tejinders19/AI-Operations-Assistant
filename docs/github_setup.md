# Publish the project to GitHub

1. Create a new empty repository on GitHub, for example `ai-operations-assistant-agentic-ai`.
2. Open a terminal in this project folder.
3. Run:

```bash
git init
git add .
git status
git commit -m "Initial AI Operations Assistant project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-operations-assistant-agentic-ai.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

**Security check:** Before committing, confirm `.env` is not staged. The `.gitignore` file excludes it. Never push an API key, password or other secret.
