import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Validate API key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("❌ GEMINI_API_KEY not found in .env file.")
    print("💡 Add to .env: GEMINI_API_KEY=your-key-here")
    exit(1)

genai.configure(api_key=api_key)

# Get model name with default
model_name = os.getenv("GEMINI_MODEL_NAME", "gemini-2.5-flash")
model = genai.GenerativeModel(model_name)

print(f"🤖 Using model: {model_name}")
system_prompt = input("Enter your system prompt: ")

print("\n✅ AI is ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("👋 Goodbye!")
        break

    final_prompt = f"{system_prompt}\n\nUser: {user_input}"
    
    try:
        response = model.generate_content(final_prompt)
        print("AI:", response.text)
    except Exception as e:
        print(f"❌ Error: {e}")
