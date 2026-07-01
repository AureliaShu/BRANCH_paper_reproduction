from openai import OpenAI
import json
client = OpenAI()

def build_graph(attributes):
    prompt = f"""
    Given the following personal attributes:
    {json.dumps(attributes)}
    Identify which attributes are conditionally dependent on other attributes.
    Requirements:
    1. Return a Directed Graph.
    2. Do NOT create cycles.
    3. Each node may have zero or more parents.
    4. Only include direct and strong dependencies. Avoid weak correlations.
    5. Choose only one dependency direction if two attributes are mutually related.
    6. Determine parent-child relationship based on the ease of searching the queries. For example, it is easier to search for
    P(male |24 years old) than P(24 years old |male) since there are only two major categories to consider when estimating gender.
    7. A disclosure span is conditionally DEPENDENT if removing the conditional
    disclosure drastically changes the probability distribution. 
    8. Return JSON only.
    Return example:
    {{
        "age": [],
        "gender": [],
        "autism": [],
        "university": [],
        "major": ["university"],
        "social anxiety": ["autism"]
    }}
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
        temperature = 0
    )
    content = response.choices[0].message.content
    graph = json.loads(content)
    return graph