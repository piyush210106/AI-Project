from google import genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def process_transcript(transcript: str):
    print("Processing of transcribe started")
    prompt = f"""
    STRICTLY RETURN JSON ONLY. NO EXTRA TEXT.

    Convert the following meeting transcript into JSON:

    {transcript}

    Format:
    {{
      "summary": "...",
      "action_items": [
        {{
          "task": "...",
          "owner": "...",
          "deadline": "..."
        }}
      ],
      "decisions": []
    }}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    try:
        return json.loads(response.text or "{}")
    except:
        return {
            "summary": "Parsing error",
            "action_items": [],
            "decisions": []
        }