from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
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
        temperature=0.8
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