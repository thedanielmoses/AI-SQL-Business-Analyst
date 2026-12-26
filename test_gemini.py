
import tomllib
from pathlib import Path
from google import genai

# Load API key securely from Streamlit secrets
secrets_path = Path(__file__).parent / ".streamlit" / "secrets.toml"

with open(secrets_path, "rb") as file:
    secrets = tomllib.load(file)

api_key = secrets["GEMINI_API_KEY"]

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Send a simple test prompt
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain SQL in one simple sentence."
)

print("Gemini API connected successfully!")
print(response.text)
