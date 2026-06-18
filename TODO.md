# TODO

## Pending Human Decision

- [ ] **Deploy to Hugging Face Spaces** — A step-by-step deployment guide and HF Spaces `README.md` (with required YAML frontmatter) have been created in `HuggingFace/README.md`. To complete deployment you need to:
  1. Create a free account at https://huggingface.co/join
  2. Create a new Space (Streamlit SDK)
  3. Choose public or private visibility (see `HuggingFace/README.md` for tradeoffs)
  4. Push the files from `App/` and `HuggingFace/README.md` to your Space repo

- [ ] **Review and merge open PRs** — Three draft PRs are open on the repo with the following completed work. Review and merge when ready:
  - PR #1: requirements.txt, .gitignore, Mistake Museum (mistakes.md)
  - PR #2: Tuned system prompt, model selector sidebar, session export, Tips #3 & #4
  - PR #3: Dependency progress chart, Tips #5 (AI as Rubber Duck), full feature set

## Completed (This Session)

- [x] **Tips #6: Context Window Management** — New tip covering context limits, summarise-before-forget, state file pattern, context drift detection, and the adversarial memory test.
- [x] **Hugging Face Spaces deployment guide** — Created `HuggingFace/README.md` with the correct YAML frontmatter for HF Spaces, a step-by-step deployment walkthrough, and a local-vs-HF tradeoff table. Reduces the human action for Hugging Face deployment to: create account → create Space → push files.

## Completed (Previous Sessions — in open PRs, not yet merged)

- [x] **Create requirements.txt** — `App/requirements.txt` with `streamlit`, `ollama`, `wikipedia`, `pandas`.
- [x] **Create .gitignore** — Excludes `__pycache__`, `*.db`, `.venv`, `.env`, `.DS_Store`.
- [x] **Create Mistake Museum** — `App/mistakes.md` template for logging AI hallucinations per README Level 2 guidance.
- [x] **Tune system prompt** — Added rules 5–7 to `App/App.py`: sycophancy resistance, pseudocode-only for code, challenge flawed premises.
- [x] **Upgrade model support** — Sidebar dropdown to choose `phi3:mini`, `llama3`, `mistral`, `gemma:2b`.
- [x] **Session export** — "Export as Markdown" download button in the sidebar.
- [x] **Dependency progress chart** — `st.line_chart` plotting the AI-to-human word ratio over the last 50 sessions.
- [x] **Tips #3: Prompt Chaining** — Decompose → draft → critique → refine loop.
- [x] **Tips #4: Evaluating AI Output Quality** — SIFT test, red flags table, 4-step eval workflow.
- [x] **Tips #5: AI as a Rubber Duck** — Narrating problems to AI to augment thinking rather than outsource it.
