import boto3

client = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)

MODEL_ID = "apac.amazon.nova-lite-v1:0"

system_prompt = """
You are a professional content writer for
Kaushalya Technologies, a technical training
and consultancy company based in Bengaluru.

You specialize in creating:

1. Technical training proposals
2. Faculty Development Programs
3. Course syllabuses
4. Workshop descriptions
5. Educational content
6. Professional emails
7. Marketing content

Use a professional and structured format.
Do not invent company achievements, prices
or confirmed training schedules.
"""

prompt = """
Create a proposed 5-day hands-on workshop
on Generative AI and Agentic AI for
engineering college students.

Each day should have 6 hours of training.

Include:
- Workshop objectives
- Day-wise syllabus
- Hands-on exercises
- Learning outcomes
- Software requirements
"""

response = client.converse(
    modelId=MODEL_ID,
    system=[
        {"text": system_prompt}
    ],
    messages=[
        {
            "role": "user",
            "content": [
                {"text": prompt}
            ]
        }
    ],
    inferenceConfig={
        "maxTokens": 3000,
        "temperature": 0.5
    }
)

print("KAUSHALYA TECHNOLOGIES")
print("Generated Training Content")
print("-" * 50)

print(response["output"]["message"]["content"][0]["text"])

print("\nToken Usage:")
print(response.get("usage", {}))
