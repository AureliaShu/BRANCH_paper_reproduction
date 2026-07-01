from openai import OpenAI
import json
client = OpenAI()
def estimate_probability(queries):
    probabilities = {}
    for query in queries:
        prompt = f"""
        Estimate the probability that a randomly selected person satisfies the following condition.
        Condition:
        {query}
        Return JSON ONLY. Example format:
        {{
            "probability": 0.17
        }}
        The probability must be a decimal number between 0 and 1.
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
        content = json.loads(response.choices[0].message.content)
        p = content["probability"]
        probabilities[query] = p
    return probabilities