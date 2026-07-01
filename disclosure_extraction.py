from openai import OpenAI
import os
import json
from dotenv import load_dotenv
load_dotenv()
client = OpenAI()

def extract_disclosures(text):
    prompt = f"""
Extract all personal disclosure explicitly disclosed in the text.
Personal Disclosure: The act of intentionally sharing personal information about oneself with
another person. This information is something that others generally wouldn't know without it being
shared. Examples include static personal attributes such as name, age, and gender, or events an
individual engages in over time, like health and education. 
If two disclosure spans convey the same information but are written slightly differently, 
DO NOT include both disclosures.

Personal disclosure example:
- age
- gender
- city
- country
- occupation
- employer
- degree
- major
- university
- income
- marital status
- children
- medical conditions
- disabilities
- vehicles
- education
- languages
- ethnicity
- religion
- military service
etc.

Expected returned JSON format:
{{
    "age": 20,
    "gender": "female",
    "major": "computer science",
    "university": "Georgia Tech",
    "autism": true,
    "social_anxiety": true
    "diabetes": true
    "ADHD": true
}}
Return JSON ONLY.
Text:
{text}
"""
    
    response = client.chat.completions.create(
        model = "gpt-4o",
        messages = [
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format = {"type": "json_object"},
        temperature = 0.0
    )
    content = response.choices[0].message.content
    return json.loads(content)