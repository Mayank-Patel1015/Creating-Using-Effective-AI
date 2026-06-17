# TODO

## Pending Human Decision
- [ ] **Deploy to Hugging Face Spaces** — Run `streamlit run App/App.py --server.headless true` and deploy to Hugging Face free tier. Requires a Hugging Face account and a decision on public vs. private visibility. See README Step 6, Level 3.

## Completed
- [x] **Create requirements.txt** — Added `App/requirements.txt` with `streamlit`, `ollama`, `wikipedia`.
- [x] **Create .gitignore** — Excludes `__pycache__`, `*.db`, `.venv`, `.env`, `.DS_Store`.
- [x] **Create Mistake Museum** — Added `App/mistakes.md` template for logging AI hallucinations per README Level 2 guidance.
- [x] **Tune system prompt** — Added rules 5–7 to `App/App.py`: never validate incorrect beliefs, pseudocode-only for code requests, challenge flawed premises before answering.
- [x] **Upgrade model support** — Added sidebar dropdown in `App/App.py` to select from `phi3:mini`, `llama3`, `mistral`, `gemma:2b`.
- [x] **Session export** — Added "Export as Markdown" download button in the sidebar of `App/App.py`.
- [x] **Dependency progress chart** — Added `st.line_chart` in the sidebar of `App/App.py` that plots the AI-to-human word ratio over time from the SQLite log.
- [x] **Tips #3: Prompt Chaining** — New tip covering the decompose → draft → critique → refine loop with a LinkedIn post example.
- [x] **Tips #4: Evaluating AI Output Quality** — New tip covering the SIFT test, red flags table, a 4-step eval workflow, and the Mistake Museum habit.
- [x] **Tips #5: AI as a Rubber Duck** — New tip on narrating problems to AI instead of just asking for answers; shifts the user from outsourcing thinking to augmenting it.
