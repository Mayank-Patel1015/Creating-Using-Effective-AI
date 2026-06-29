# TODO

## Pending Human Decision

- [ ] **Deploy to Hugging Face Spaces** — A step-by-step deployment guide and HF Spaces `README.md` (with required YAML frontmatter) have been created in `HuggingFace/README.md` (in PR #4). To complete deployment you need to:
  1. Create a free account at https://huggingface.co/join
  2. Create a new Space (Streamlit SDK)
  3. Choose public or private visibility (see `HuggingFace/README.md` for tradeoffs)
  4. Push the files from `App/` and `HuggingFace/README.md` to your Space repo

- [ ] **Review and merge open PRs** — Fourteen draft PRs contain all the completed work below. Review and merge when ready:
  - PR #1: requirements.txt, .gitignore, Mistake Museum (mistakes.md)
  - PR #2: Tuned system prompt, model selector sidebar, session export, Tips #3 & #4
  - PR #3: Dependency progress chart, Tips #5 (AI as Rubber Duck), full feature set
  - PR #4: Tips #6 (Context Window Management), HuggingFace deployment guide
  - PR #5: Tips #7 (Role-Based Prompting)
  - PR #6: Tips #8 (Chain-of-Thought Prompting)
  - PR #7: Tips #9 (Few-Shot Prompting)
  - PR #8: Tips #10 (Meta-Prompting)
  - PR #9: Tips #11 (Structured Output Prompting)
  - PR #10: Tips #12 (Prompting for Uncertainty)
  - PR #11: Tips #13 (Retrieval-Augmented Generation)
  - PR #12: Tips #14 (Agentic Thinking)
  - PR #13: Tips #15 (Prompt Versioning)
  - PR #14 (this PR): Tips #16 (Knowing When Not to Use AI), this TODO.md

## Completed (This Session)

- [x] **Tips #16: Knowing When Not to Use AI** — Meta-tip covering the four signals that AI is the wrong tool (can't evaluate the answer, value is in the struggle, high-stakes unverifiable decisions, work that must be genuinely yours), the Pause Test, a decision table, adversarial pairing with Tips #2/#4/#5/#12, and five anti-patterns (reflex reach, sycophancy trap, fluency illusion, skill bypass, false security).
- [x] **Updated TODO.md** — Full audit across all sessions; reflects all 14 open PRs and the two items requiring human action.

## Completed (Previous Sessions — in open PRs, not yet merged)

- [x] **Create requirements.txt** — `App/requirements.txt` with `streamlit`, `ollama`, `wikipedia`, `pandas`. (PR #1)
- [x] **Create .gitignore** — Excludes `__pycache__`, `*.db`, `.venv`, `.env`, `.DS_Store`. (PR #1)
- [x] **Create Mistake Museum** — `App/mistakes.md` template for logging AI hallucinations per README Level 2 guidance. (PR #1)
- [x] **Tune system prompt** — Added rules 5–7 to `App/App.py`: sycophancy resistance, pseudocode-only for code, challenge flawed premises. (PR #2 & #3)
- [x] **Upgrade model support** — Sidebar dropdown to choose `phi3:mini`, `llama3`, `mistral`, `gemma:2b`. (PR #2 & #3)
- [x] **Session export** — "Export as Markdown" download button in the sidebar. (PR #2 & #3)
- [x] **Dependency progress chart** — `st.line_chart` plotting the AI-to-human word ratio over the last 50 sessions. (PR #3)
- [x] **Tips #3: Prompt Chaining** — Decompose → draft → critique → refine loop. (PR #2 & #3)
- [x] **Tips #4: Evaluating AI Output Quality** — SIFT test, red flags table, 4-step eval workflow. (PR #2 & #3)
- [x] **Tips #5: AI as a Rubber Duck** — Narrating problems to AI to augment thinking rather than outsource it. (PR #3)
- [x] **Tips #6: Context Window Management** — Context limits, summarise-before-forget, state file pattern, context drift detection, adversarial memory test. (PR #4)
- [x] **HuggingFace deployment guide** — `HuggingFace/README.md` with YAML frontmatter, deployment walkthrough, local-vs-HF tradeoff table. (PR #4)
- [x] **Tips #7: Role-Based Prompting** — Role assignment pattern, role stacking, anti-patterns, before/after example, integration with Tip #1. (PR #5)
- [x] **Tips #8: Chain-of-Thought Prompting** — Step-by-step reasoning, CoT trigger phrases, self-consistency trick, anti-patterns, integration with Tip #1. (PR #6)
- [x] **Tips #9: Few-Shot Prompting** — Core few-shot pattern, zero/one/few-shot comparison table, real-world examples, anti-patterns, integration with Tip #1. (PR #7)
- [x] **Tips #10: Meta-Prompting** — Using AI to write, critique, and stress-test your own prompts; 5-step prompt improvement loop; anti-patterns. (PR #8)
- [x] **Tips #11: Structured Output Prompting** — The 3-part structure command (schema + example + constraint), format-by-use-case table, real-world example, adversarial pairing with Tip #1, anti-patterns, quick-start template. (PR #9)
- [x] **Tips #12: Prompting for Uncertainty** — Four uncertainty techniques, calibration test, real-world medical/legal example, adversarial pairing with Tip #1, structured confidence scores via Tip #11, anti-patterns, quick-start template. (PR #10)
- [x] **Tips #13: Retrieval-Augmented Generation (RAG)** — Core fetch→inject→ask pattern, three levels of RAG, extending App.py to local files, real-world policy document example, adversarial pairing with Tips #1/#4/#11/#12, anti-patterns. (PR #11)
- [x] **Tips #14: Agentic Thinking** — Multi-step AI workflows using a Plan → Execute → Verify loop; why one-shot prompts fail on complex tasks; the mandatory verification step with reusable template; when to stay in the loop vs. chain steps automatically; adversarial pairing with Tips #1/#11/#12/#13; anti-patterns. (PR #12)
- [x] **Tips #15: Prompt Versioning** — Write → Label → Compare → Retire loop, real-world tutor prompt improvement example, plain-text version storage structure, A/B testing without infrastructure (5-input rubric method), when-to-version-vs-patch decision table, adversarial pairing with Tips #1/#4/#10/#11, anti-patterns, quick-start version log template. (PR #13)
