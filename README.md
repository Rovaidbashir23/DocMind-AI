# DocMind AI
CPU-first private document intelligence desktop application.

## Setup
Use Python 3.11 or 3.12. On Windows/macOS install Python with Tk support; on Debian/Ubuntu install python3-tk. Open a terminal in this folder.

```
python -m venv .venv
```
Activate: Windows PowerShell `.venv\Scripts\Activate.ps1`; macOS/Linux `source .venv/bin/activate`.

On Windows/Linux install CPU PyTorch first: `python -m pip install torch --index-url https://download.pytorch.org/whl/cpu`. On macOS use `python -m pip install torch`.

```
python -m pip install -r requirements.txt
python app.py
```
First semantic search downloads MiniLM weights from Hugging Face. Subsequent searches use cached weights. For generated answers install Ollama from https://ollama.com/download and run `ollama pull qwen2.5:1.5b`. Ensure Ollama is running locally, then enable the generation checkbox. No API key is needed. Downloads require internet; document text is processed locally. For strict offline use, pre-download all models and set HF_HUB_OFFLINE=1 before launching.

## Demo
Import sample.txt. Ask “What is the refund window?” in evidence mode, then in generation mode. Summarize and export the result. Try an unrelated question to inspect retrieval limitations.

## Architecture
Tkinter → document parser → overlapping word chunks → MiniLM CPU embeddings → cosine similarity → top five excerpts → optional local Qwen generation → cited evidence. Summarization is per chunk. No server or paid API is required.

## Limitations
Text PDFs only; DOCX paragraph text only (no tables or embedded images). Index is in memory. Retrieval always returns nearest passages even for unrelated questions; generated citations and answers require human verification. Long documents may be slow, especially summarization. No measured accuracy or speed claims yet. Test with your own hardware and documents before client delivery. Model and dependency licenses should be reviewed for redistribution.

## Portfolio description
Built a CPU-first desktop RAG application with local semantic search, optional offline LLM inference, source-linked evidence, document parsing and export. Demonstrate retrieval accuracy and latency using your own labeled test questions before claiming performance.
