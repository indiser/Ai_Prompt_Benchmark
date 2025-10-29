# prompt_benchmark.py
# Run: python prompt_benchmark.py

import google.generativeai as genai
import csv
import os
import time
from tqdm import tqdm
from dotenv import load_dotenv

# -------------------------------
# 🔑 STEP 1: CONFIGURE GEMINI
# -------------------------------
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("❌ GEMINI_API_KEY not found in .env file.")
    exit(1)

genai.configure(api_key=api_key)

model_name = os.getenv("GEMINI_MODEL_NAME", "gemini-2.5-flash")
model = genai.GenerativeModel(model_name)
print(f"🤖 Using model: {model_name}")

# -------------------------------
# 📁 STEP 2: SETUP FOLDERS
# -------------------------------
input_folder = "system_prompts"  # Folder containing .txt files
output_file = "benchmark_results.csv"

if not os.path.exists(input_folder):
    print(f"❌ Folder '{input_folder}' not found. Please create it and add .txt prompt files.")
    exit(1)

# -------------------------------
# 💬 STEP 3: DEFINE TEST QUESTION
# -------------------------------
test_question = "Tell me about yourself."

# -------------------------------
# 📊 STEP 4: PREPARE OUTPUT CSV
# -------------------------------
with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Filename", "Response", "Word Count", "Response Time (s)"])

    # Load all .txt prompts
    prompt_files = [f for f in os.listdir(input_folder) if f.endswith(".txt")]

    if not prompt_files:
        print(f"❌ No .txt files found in '{input_folder}'. Add your system prompt files.")
        exit(1)

    print(f"✅ Found {len(prompt_files)} prompt files in '{input_folder}'\n")

    # -------------------------------
    # ⚙️ STEP 5: TEST EACH PROMPT
    # -------------------------------
    for filename in tqdm(prompt_files, desc="Testing Prompts", unit="file"):
        file_path = os.path.join(input_folder, filename)
        with open(file_path, "r", encoding="utf-8") as f:
            system_prompt = f.read().strip()

        final_prompt = f"{system_prompt}\n\nUser: {test_question}"

        start_time = time.time()
        try:
            response = model.generate_content(final_prompt)
            elapsed = round(time.time() - start_time, 2)
            reply = response.text.strip() if response.text else "(no response)"
            word_count = len(reply.split())
        except Exception as e:
            elapsed = round(time.time() - start_time, 2)
            reply = f"(error: {e})"
            word_count = 0

        writer.writerow([filename, reply, word_count, elapsed])

print(f"\n🎉 Benchmark complete! Results saved in '{output_file}'.")
