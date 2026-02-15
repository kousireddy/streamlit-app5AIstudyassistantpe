import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# Take user inputs
topic = input("Enter topic: ")
level = input("Enter difficulty level (Beginner/Intermediate/Advanced): ")
format_type = input("Enter format (paragraph / bullet points / Q&A): ")

# Let user choose prompt style
prompt_type = input("Choose explanation style (simple/advanced): ").lower()

# Select correct file
prompt_file_path = f"prompts/{prompt_type}.txt"

if not os.path.exists(prompt_file_path):
    print("Invalid choice. Using simple.txt as default.")
    prompt_file_path = "prompts/simple.txt"

# Read selected prompt template
with open(prompt_file_path, "r", encoding="utf-8") as file:
    template = file.read()

# Replace placeholders
prompt = template.format(
    topic=topic,
    level=level,
    format_type=format_type
)

# Initialize model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
    google_api_key=api_key
)

# Generate response
response = llm.invoke(prompt)

print("\n===== AI Study Assistant Output =====\n")
print(response.content)
