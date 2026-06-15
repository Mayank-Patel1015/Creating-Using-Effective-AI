# TODO

## In Progress / Pending Human Decision
- [ ] **Deploy to Hugging Face Spaces** — Run `streamlit run app.py --server.headless true` and deploy to Hugging Face free tier. Requires Hugging Face account setup and deciding on public vs. private deployment.

## Backlog
- [ ] **Tune system prompt** — Experiment with prompt variations in `App/App.py`. Possible additions: force pseudocode-only for code questions, add domain-specific restrictions, test sycophancy resistance.
- [ ] **Add Tips #3+** — Expand the `Tips/` directory with additional AI usage tips (e.g., prompt chaining, context management, evaluating AI output quality).
- [ ] **Upgrade model support** — Allow users to select from multiple Ollama models via a sidebar dropdown (e.g., phi3:mini, llama3, mistral).
- [ ] **Session export** — Add a "Download session as Markdown" button to let users save their coaching sessions.

## Completed
- [x] **Create requirements.txt** — Added `App/requirements.txt` listing all Python dependencies for easier environment setup.
- [x] **Create .gitignore** — Added `.gitignore` to exclude Python cache, SQLite databases, and virtual environment directories.
- [x] **Create Mistake Museum** — Added `App/mistakes.md` template for tracking AI hallucinations and incorrect answers per README Level 2 guidance.
