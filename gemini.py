from google import genai

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client(
    api_key="AIzaSyCwnRgg3udZbNz2vYBPFLxpeYnSKg5ulCk"
    )

response = client.models.generate_content(
    model="gemini-2.5-flash", contents=" add of 2 numbers using python"
)
print(response.text)