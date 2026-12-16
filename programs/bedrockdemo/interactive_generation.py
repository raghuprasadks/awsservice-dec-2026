import boto3

client = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)

MODEL_ID = "apac.amazon.nova-lite-v1:0"

def generate_text(prompt):

    response = client.converse(
        modelId=MODEL_ID,
        messages=[
            {
                "role": "user",
                "content": [
                    {"text": prompt}
                ]
            }
        ],
        inferenceConfig={
            "maxTokens": 1024,
            "temperature": 0.5
        }
    )

    return response["output"]["message"]["content"][0]["text"]


print("Welcome to Amazon Bedrock Text Generator")

while True:

    prompt = input("\nEnter your prompt: ")

    if prompt.lower() == "exit":
        print("Application terminated.")
        break

    if not prompt.strip():
        continue

    try:
        result = generate_text(prompt)
        print("\nGenerated Text:\n")
        print(result)

    except Exception as e:
        print("Error:", e)
