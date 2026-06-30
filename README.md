# PaperLens Offline (PaperStruct AI)

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Checked with mypy](https://www.mypy-lang.org/static/mypy_badge.svg)](https://mypy-lang.org/)
[![GitLab CI](https://img.shields.io/badge/GitLab-CI-orange)](.gitlab-ci.yml)

An offline AI-powered research paper analyzer that extracts structured knowledge from academic papers and builds a searchable local knowledge base.

## 📚 Documentation

- [User Manual](USER_MANUAL.md) - How to run and use the application
- [Agents Architecture](AGENTS.md) - Details on local LLM usage
- [Contributing](CONTRIBUTING.md) - How to contribute to this repository
- [Code of Conduct](CODE_OF_CONDUCT.md) - Community guidelines
- [Security](SECURITY.md) - Security policies and reporting
- [Changelog](CHANGELOG.md) - Version history

## 🚀 Overview

Researchers and students spend significant time reading lengthy research papers to identify key information such as objectives, methodology,
datasets, results, limitations, and future work. Most existing AI assistants require an internet connection and upload sensitive research documents
to cloud services, making them unsuitable for confidential or offline environments.

PaperLens provides an **offline-first, CPU-optimized solution** that transforms research papers into structured, searchable data entirely on the user's local device.

## 💻 CPU-First Design

This project is built from the ground up to run entirely on a CPU.

- **No CUDA or GPU required:** Inference has been designed for standard laptop CPUs.
- **Optimized Runtime:** Uses Ollama with the lightweight Qwen2.5:3B model to ensure fast processing without specialized hardware.
- **Efficient Stack:** Powered by SQLite and Streamlit, keeping the footprint minimal and performance high on standard machines.

## 🔌 Offline-First

After the initial setup and downloading the model using Ollama, every core feature works without an internet connection.

**No cloud APIs are used during inference.**

Offline features include:

- Upload PDF
- Extract text
- Semantic chunking
- Local inference
- JSON generation
- SQLite storage
- Search
- Dashboard

## 🎯 Features

- **CPU Optimized**: Designed to run efficiently on standard processors without requiring a GPU.
- **Local LLM Inference**: Leverages lightweight, local language models via Ollama to generate strict JSON outputs.
- **Offline Search**: Query your local knowledge base without any internet connectivity.
- **SQLite Knowledge Base**: Persists extracted data into normalized tables for efficient multidimensional searching.
- **JSON Extraction**: Uses structured prompts to extract Title, Authors, Methodology, Results, Datasets, and more.
- **Privacy Preserving**: 100% offline processing ensures complete data privacy.
- **No Cloud Dependency**: Works entirely on your machine, free from external API rate limits or subscriptions.
- **Intelligent PDF Extraction**: Uses PyMuPDF to extract and normalize text from academic PDFs.
- **Semantic Chunking**: Intelligently chunks paper sections for optimal LLM context windows.

## 🏗️ Architecture

```text
PDF
 ↓
PyMuPDF
 ↓
Text Cleaning
 ↓
Semantic Chunking
 ↓
Local Ollama (Qwen2.5:3B)
 ↓
Structured JSON
 ↓
SQLite
 ↓
Streamlit Dashboard
```

## ❓ Why PaperLens?

Local AI is essential for modern research workflows:

- **Privacy & Research Confidentiality**: Keep your unreleased or proprietary research completely private.
- **Offline Use**: Work from anywhere, even without Wi-Fi.
- **CPU-First**: Accessible to anyone with a standard laptop—no expensive GPUs needed.
- **No Vendor Lock-in**: Fully independent of proprietary cloud APIs.
- **Open Source**: Licensed under AGPL, ensuring the code remains free and open.

## 📄 Supported Documents

PaperLens is optimized for parsing and extracting data from:

- IEEE
- Springer
- ACM
- arXiv
- Research PDFs
- Technical reports

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **PDF Parsing**: PyMuPDF (`fitz`)
- **Local LLM**: Ollama
- **Database**: SQLite
- **Language**: Python 3.10+

## ⚙️ How It Works

1. **Upload PDF**: The user uploads an academic PDF via the Streamlit UI.
2. **Extract & Clean**: The system extracts text blocks and normalizes them, removing irrelevant headers/footers.
3. **Chunk**: Text is split into coherent semantic sections to avoid overwhelming the local model.
4. **Extract (LLM)**: An Ollama-powered local model processes the chunks with strict prompts to output structured JSON (Title, Authors,
   Methodology, Results, Datasets, etc.).
5. **Validate & Store**: The JSON is validated against a Pydantic schema and saved relationally in SQLite.
6. **Search & Visualize**: Users can explore their library, filter by domain/year/algorithm, and compare papers.

## 📁 Project Structure

```text
paperlens/
├── app.py                  # Main Streamlit UI entry point
├── frontend/               # UI components (dashboard, upload, search, history)
├── ingestion/              # PDF reading and text extraction
├── processing/             # Text cleaning and semantic chunking
├── ai/                     # Ollama integration, prompting, and JSON validation
├── database/               # SQLite connection and schema management
├── schemas/                # Pydantic schemas for structured output
└── requirements.txt
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- [Ollama](https://ollama.com/) installed and running locally.

### Installation

1. Clone the repository:

   ```bash
   git clone <your-repo-url>
   cd <your-repo-name>
   ```

2. Pull the required model via Ollama:

   ```bash
   ollama pull qwen2.5:3b
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   streamlit run app.py
   ```

## 🏃 Running Completely Offline

Here is the exact workflow to demo the offline capabilities of PaperLens:

1. Install dependencies.
2. Pull the Ollama model once (`ollama pull qwen2.5:3b`).
3. Disconnect Wi-Fi.
4. Start Ollama.
5. Run Streamlit (`streamlit run app.py`).
6. Upload a research paper.
7. Extract structured information.
8. Search previous papers.

All processing continues without internet!

## ⚡ Performance

- **Model**: Qwen2.5:3B
- **Runtime**: Ollama
- **Inference**: CPU Only
- **Database**: SQLite
- **Average processing**: Depends on paper length and CPU.

## 📸 Screenshots

### Home

*[Placeholder for Home Screenshot]*

### Upload

*[Placeholder for Upload Screenshot]*

### Search

*[Placeholder for Search Screenshot]*

### Structured Output

*[Placeholder for Structured Output Screenshot]*

### Analytics

*[Placeholder for Analytics Screenshot]*

## 💡 Future Enhancements

- **FAISS Semantic Search**: Integrate embedding-based vector search.
- **OCR Support**: Add EasyOCR to support scanned PDFs and images.
- **Citation Graph**: Map relationships between different papers and their references.
- **Knowledge Graph**: Visualize relationships between papers based on shared datasets, algorithms, and citations.
- **Multi-document Comparison**: Compare methodologies and results across multiple papers side-by-side.
- **Batch Processing**: Process entire folders of PDFs concurrently.

## 🙌 Acknowledgements

Built for the CPU-First Offline AI Hackathon.

Powered by:

- Streamlit
- Ollama
- PyMuPDF
- SQLite
- Pydantic
