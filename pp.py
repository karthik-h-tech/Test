import google.generativeai as genai

# Replace with your Gemini API key
genai.configure(api_key="YOUR_API_KEY")

# Load the model
model = genai.GenerativeModel("gemini-1.5-flash")

# Ask the AI to generate a question
prompt = "Generate one interview question for a Python backend developer."

response = model.generate_content(prompt)

print("AI Interviewer:")
print(response.text)