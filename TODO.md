# TODO

## Pending Human Decision
- [ ] **Deploy to Hugging Face Spaces** — Run `streamlit run app.py --server.headless true` and deploy to Hugging Face free tier. Requires Hugging Face account setup and deciding on public vs. private deployment.

## Completed
- [x] **Create requirements.txt** — Added `App/requirements.txt` listing all Python dependencies for easier environment setup.
- [x] **Create .gitignore** — Added `.gitignore` to exclude Python cache, SQLite databases, and virtual environment directories.
- [x] **Create Mistake Museum** — Added `App/mistakes.md` template for tracking AI hallucinations and incorrect answers per README Level 2 guidance.
- [x] **Tune system prompt** — Added rules 5-7 to `App/App.py`: never validate wrong beliefs, pseudocode-only for code requests, challenge flawed premises.
- [x] **Add Tips #3+** — Added `Tips/#3 Prompt Chaining` and `Tips/#4 Evaluating AI Output Quality` to the Tips/ directory.
- [x] **Upgrade model support** — Added sidebar dropdown in `App/App.py` to select from phi3:mini, llama3, mistral, gemma:2b.
- [x] **Session export** — Added "Export as Markdown" download button in the sidebar of `App/App.py`.
