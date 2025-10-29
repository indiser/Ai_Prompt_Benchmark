# prompt_benchmark_ollama.py
# Run: python prompt_benchmark_ollama.py

import requests
import csv
import os
import time
import shutil
from tqdm import tqdm

# -------------------------------
# 🔑 STEP 1: CONFIGURE MODEL & API
# -------------------------------
OLLAMA_MODEL_NAME = "qwen:1.8b"
OLLAMA_API_URL = "http://127.0.0.1:11434/api/chat"

# -------------------------------
# 📁 STEP 2: SETUP FOLDERS
# -------------------------------
input_folder = "system_prompts"
output_file = "benchmark_results_ollama.csv"

if not os.path.exists(input_folder):
    print(f"❌ Folder '{input_folder}' not found. Please create it and add .txt prompt files.")
    exit(1)

# -------------------------------
# 💬 STEP 3: TEST QUESTION
# -------------------------------
test_question = "Tell me about yourself."

# -------------------------------
# 📊 STEP 4: BACKUP & PREPARE CSV
# -------------------------------
if os.path.exists(output_file):
    backup = f"{output_file}.backup"
    shutil.copy2(output_file, backup)
    print(f"📦 Backed up existing results to '{backup}'")

prompt_files = [f for f in os.listdir(input_folder) if f.endswith(".txt")]

if not prompt_files:
    print(f"❌ No .txt files found in '{input_folder}'. Add your system prompt files.")
    exit(1)

print(f"✅ Found {len(prompt_files)} prompt files")
print(f"🚀 Testing with model: '{OLLAMA_MODEL_NAME}'\n")

# -------------------------------
# ⚙️ STEP 5: RUN BENCHMARK
# -------------------------------
results = []

for filename in tqdm(prompt_files, desc="Testing Prompts", unit="file"):
    file_path = os.path.join(input_folder, filename)
    with open(file_path, "r", encoding="utf-8") as f:
        system_prompt = f.read().strip()

    payload = {
        "model": OLLAMA_MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": test_question}
        ],
        "stream": False
    }

    start_time = time.time()
    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=120)
        elapsed = round(time.time() - start_time, 2)

        if response.status_code == 200:
            data = response.json()
            reply = data.get("message", {}).get("content", "").strip() or "(empty response)"
            word_count = len(reply.split())
            status = "✅"
        else:
            reply = f"(HTTP {response.status_code}: {response.text[:100]})"
            word_count = 0
            status = "❌"

    except Exception as e:
        elapsed = round(time.time() - start_time, 2)
        reply = f"(error: {e})"
        word_count = 0
        status = "❌"

    results.append([filename, status, word_count, elapsed, reply[:200].replace("\n", " ") + ("..." if len(reply) > 200 else "")])

# -------------------------------
# 💾 STEP 6: SAVE RESULTS
# -------------------------------
with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Filename", "Status", "Word Count", "Response Time (s)", "Response Preview"])
    writer.writerows(results)

# -------------------------------
# 📊 STEP 7: SUMMARY
# -------------------------------
success = sum(1 for r in results if r[1] == "✅")
fail = len(results) - success
avg_time = round(sum(r[3] for r in results) / len(results), 2)

print(f"\n🎉 Benchmark complete!")
print(f"📂 Results saved in '{output_file}'")
print(f"✅ Successful: {success} | ❌ Failed: {fail}")
print(f"⚡ Average response time: {avg_time}s")
