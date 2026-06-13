from openai import OpenAI
from config.settings import (
    BASE_URL,
    API_KEY,
    MODEL_NAME,
    TEMPERATURE
)

client = OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY
)

def generate_employee_data(num_employees):

    prompt = f"""
    Generate {num_employees} realistic employee records.

    Format:
    Name - Gender

    Example:
    Rahul Sharma - Male
    Priya Singh - Female

    Rules:
    - One employee per line
    - Only Male or Female
    - No numbering
    - No extra text
    """

    response = client.chat.completions.create(
        model="phi-3.1-mini-4k-instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=TEMPERATURE
    )

    text = response.choices[0].message.content

    employee_data = []

    lines = text.split("\n")

    for line in lines:

        if "-" in line:

            parts = line.split("-")

            if len(parts) == 2:

                name = parts[0].strip()

                gender = parts[1].strip()

                employee_data.append({
                    "name": name,
                    "gender": gender
                })

    return employee_data