#gemini api: AIzaSyDdVsccoifdy3HulMt9XkDSI1j8-cTO2dI

from google import genai

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Explain how AI works in a few words",
)

print(response.text)