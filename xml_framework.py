
import os
from dotenv import load_dotenv
from openai import OpenAI
import xml.etree.ElementTree as ET

# Load API key
load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("OpenRouter API key missing in .env")

# OpenRouter connection
client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

# Sample resume
sample_resume_text = """
Rajasri Mudusu
Contact: +91 9876543210
Email: rajasri@example.com
Experience: GenAI Engineer Intern at Craftechco (2026).
Skills: Python, JavaScript, Anthropic API, Firebase Firestore.
"""

# System prompt
system_instruction = """
Extract Full Name, Email and Primary Skills.

Return only this XML structure:

<data>
<full_name>Candidate Name</full_name>
<email>candidate@example.com</email>
<primary_skills>Python, JavaScript</primary_skills>
</data>

Do not include greetings or explanations.
Do not include text outside the XML tags.
"""

def extract_structured_payload(raw_text):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            temperature=0,
            max_tokens=500,
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": raw_text}
            ]
        )

        result = response.choices[0].message.content.strip()

        # Validate XML
        root = ET.fromstring(result)

        if root.tag != "data":
            raise ValueError("Invalid XML root tag")

        for tag in ["full_name", "email", "primary_skills"]:
            if root.find(tag) is None:
                raise ValueError(f"Missing XML tag: {tag}")

        return result

    except Exception as e:
        return f"Operational Engine Error: {str(e)}"


if __name__ == "__main__":
    print("Executing Day 3 XML Extraction Framework")

    output = extract_structured_payload(sample_resume_text)

    print("\nExtracted XML Output:")
    print(output)
