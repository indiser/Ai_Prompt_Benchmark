import os, ollama

# Try both of these if needed
os.environ["OLLAMA_HOST"] = "http://127.0.0.1:11434"
# os.environ["OLLAMA_HOST"] = "http://localhost:11434"

print("Trying to connect to:", os.getenv("OLLAMA_HOST"))

try:
    info = ollama.list()
    print("✅ Connection successful!")
    print(info)
except Exception as e:
    print("❌ Connection failed.")
    print("Error:", e)
