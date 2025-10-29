# 🤖 AI System Prompt Benchmark Tool

A Python-based benchmarking suite for evaluating and comparing AI system prompts across different platforms using Google's Gemini API.

## 📋 Overview

This project provides tools to test and analyze various AI assistant system prompts from popular platforms including Bolt, Claude, GPT-5, Perplexity, Replit, Warp, Windsurf, and Emergent. It measures response quality, word count, and response time to help understand how different system prompts influence AI behavior. Supports both Google Gemini API and local Ollama models.

## ✨ Features

- **Interactive Chat Interface** (`bot.py`) - Test custom system prompts in real-time with Gemini
- **Automated Benchmarking** (`bot2.py`) - Batch test multiple system prompts with Gemini API
- **Local Model Support** (`local-bot.py`) - Benchmark using Ollama for offline testing
- **Performance Metrics** - Track response time, word count, and output quality
- **CSV Export** - Results saved for further analysis and comparison
- **Environment Configuration** - Secure API key management via `.env` file
- **10 Pre-configured Prompts** - Industry-standard system prompts from leading AI platforms

## 🚀 Quick Start

### Prerequisites

```bash
pip install google-generativeai tqdm python-dotenv requests
```

### Environment Setup

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your-api-key-here
GEMINI_MODEL_NAME=gemini-2.5-flash
```

### Interactive Mode

```bash
python bot.py
```

Enter your system prompt and start chatting. Type `exit` to quit.

### Benchmark Mode (Gemini)

```bash
python bot2.py
```

Automatically tests all prompts in the `system_prompts/` folder and generates `benchmark_results.csv`.

### Local Benchmark Mode (Ollama)

```bash
python local-bot.py
```

Tests prompts using local Ollama models and generates `benchmark_results_ollama.csv`. Requires Ollama running on `http://127.0.0.1:11434`.

## 📁 Project Structure

```
Bot/
├── bot.py                           # Interactive chat interface (Gemini)
├── bot2.py                          # Automated benchmark tool (Gemini)
├── local-bot.py                     # Automated benchmark tool (Ollama)
├── test.py                          # Ollama connection test utility
├── .env                             # Environment variables (API keys)
├── benchmark_results.csv            # Gemini benchmark results
├── benchmark_results_ollama.csv     # Ollama benchmark results
├── systemenv/                       # Python virtual environment
└── system_prompts/                  # Collection of AI system prompts
    ├── bolt-prompt.txt
    ├── claud-4-sonnet-agent.txt
    ├── claud-sytem-prompt.txt
    ├── emergent-prompt.txt
    ├── gpt-5-agent-prompt.txt
    ├── gpt-5-prompt.txt
    ├── perplexity-prompt.txt
    ├── replit-prompt.txt
    ├── warp-prompt.txt
    └── windsurf-prompt.txt
```

## 📊 Benchmark Results

The tool evaluates each system prompt using a standardized test question and measures:

- **Response Quality** - Full AI response text
- **Word Count** - Length of generated response
- **Response Time** - Processing time in seconds

Results are automatically saved to `benchmark_results.csv` for analysis.

## 🔧 Configuration

### Gemini Configuration

Update `.env` file:

```env
GEMINI_API_KEY=your-api-key-here
GEMINI_MODEL_NAME=gemini-2.5-flash
```

### Ollama Configuration

Edit `local-bot.py` to change model:

```python
OLLAMA_MODEL_NAME = "qwen:1.8b"  # Change to your preferred model
OLLAMA_API_URL = "http://127.0.0.1:11434/api/chat"
```

### Test Question

Modify the test question in `bot2.py` or `local-bot.py`:

```python
test_question = "Tell me about yourself."
```

## 📝 Adding Custom Prompts

1. Create a `.txt` file in the `system_prompts/` folder
2. Add your system prompt content
3. Run `bot2.py` to include it in the benchmark

## 🛠️ Built With

- **Python 3.x** - Core programming language
- **Google Gemini API** - Cloud AI model (gemini-2.5-flash)
- **Ollama** - Local AI model support (qwen:1.8b)
- **python-dotenv** - Environment variable management
- **tqdm** - Progress bar visualization
- **requests** - HTTP client for Ollama API

## 📄 License

This project is open source and available for educational and research purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to submit system prompts from other AI platforms or improvements to the benchmarking methodology.

## 🧪 Testing Ollama Connection

Use `test.py` to verify Ollama is running:

```bash
python test.py
```

---

**Note:** Keep your API keys secure. The `.env` file is gitignored to prevent accidental commits.
