---
title: AI Literacy Coach
emoji: 🧠
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: "1.35.0"
app_file: App.py
pinned: false
license: bsl-1.0
short_description: A local-first AI tutor that makes you smarter, not dependent.
---

# AI Literacy Coach — Hugging Face Space

> **Note**: This app is designed to run **locally** with Ollama. On Hugging Face Spaces the Ollama backend is not available, so the deployment uses a fallback mode (see below).

## What This App Does

A Streamlit chatbot that tutors you in AI literacy:
- Refuses to answer facts without a Wikipedia source
- Forces Socratic thinking instead of spoon-feeding answers
- Tracks whether you're getting smarter or lazier over time
- Logs your dependency ratio to a local SQLite database

## Deploying to Hugging Face Spaces (Step-by-Step)

### Prerequisites
- A free [Hugging Face account](https://huggingface.co/join)
- `huggingface_hub` installed: `pip install huggingface_hub`

### Steps

1. **Create a new Space**
   - Go to https://huggingface.co/new-space
   - Choose **Streamlit** as the SDK
   - Set visibility: **Public** (free) or **Private** (requires Pro plan)
   - Name it something like `ai-literacy-coach`

2. **Clone your Space repository**
   ```bash
   git clone https://huggingface.co/spaces/<your-username>/ai-literacy-coach
   cd ai-literacy-coach
   ```

3. **Copy the app files into the Space repo**
   ```bash
   cp /path/to/Creating-Using-Effective-AI/App/App.py .
   cp /path/to/Creating-Using-Effective-AI/HuggingFace/README.md .
   cp /path/to/Creating-Using-Effective-AI/App/requirements.txt .
   ```

4. **Edit requirements.txt for HF Spaces** (Ollama runs locally, not on HF):
   ```
   streamlit>=1.35.0
   wikipedia
   pandas
   ```
   Remove `ollama` from requirements since it won't be available on HF.

5. **Push to your Space**
   ```bash
   git add .
   git commit -m "Deploy AI Literacy Coach"
   git push
   ```

6. **The Space builds automatically.** Visit `https://huggingface.co/spaces/<your-username>/ai-literacy-coach` — it will be live within ~2 minutes.

### Hugging Face vs. Local

| Feature | Local (Ollama) | Hugging Face Spaces |
|---|---|---|
| Privacy | 100% — nothing leaves your machine | Conversations visible to HF |
| Cost | Free | Free (public spaces) |
| Ollama models | phi3:mini, llama3, mistral | Not available |
| Cold start | Instant | ~30s after inactivity |
| Data persistence | SQLite on disk | Resets on restart |

### Decision Guide

- **Share with friends/colleagues** → Public HF Space (free, zero setup for them)
- **Keep conversations private** → Run locally with Ollama
- **Demo / portfolio** → Public HF Space with a note that Ollama features require local setup

## Files in This Directory

| File | Purpose |
|---|---|
| `README.md` | This file — also used as the HF Spaces card (YAML frontmatter required) |
