import os
import json
from google import genai
from dotenv import load_dotenv
from analytics import compare_neighborhoods

# Load the API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-3.5-flash-lite"


# Generate an AI report based on neighborhood data
def generate_analysis(zip1, zip2):

    if not API_KEY:
        raise ValueError("Gemini API key is missing")

    # Get validated comparison data
    comparison = compare_neighborhoods(zip1, zip2)

    data = json.dumps(comparison, indent=2)

    # Build a data-grounded prompt
    prompt = f"""
You are an NYC neighborhood data analyst.

Compare the two neighborhoods using the NYC 311
complaint data provided below.

Data period: November 2026.

DATA:
{data}

Generate a report with four sections:

1. Neighborhood Overview
Summarize the total complaints in each neighborhood.

2. Key Differences
Compare complaint counts and percentages.
Highlight the most important differences.

3. Practical Considerations
Explain what residents may want to investigate
before choosing a neighborhood.

4. Data Limitations
Explain that complaint counts are not crime rates.
Reporting behavior and population size may differ.
The data covers only one month and selected ZIP codes.
The categories are based on custom classification rules.

Requirements:
- Use only the provided data for factual claims.
- Include specific numbers to support conclusions.
- Do not invent statistics or neighborhood facts.
- Distinguish percentages from percentage points.
- Do not claim that one neighborhood is safer.
- Use clear and simple English.
- Keep the report within 350 words.
"""

    # Connect to Gemini
    client = genai.Client(api_key=API_KEY)

    # Generate the AI report
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise RuntimeError("Gemini returned an empty response")

    return {
        "model": MODEL_NAME,
        "data": comparison,
        "analysis": response.text
    }


# Test the AI analysis
if __name__ == "__main__":

    result = generate_analysis("11101", "10021")

    print("Model:", result["model"])
    print("\nAI Generated Report:\n")
    print(result["analysis"])
