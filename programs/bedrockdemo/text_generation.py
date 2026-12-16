import boto3

# Create Amazon Bedrock Runtime client
client = boto3.client(
    service_name="bedrock-runtime",
    region_name="ap-south-1"
)

# Amazon Nova Lite APAC inference profile
model_id = "apac.amazon.nova-lite-v1:0"

# Input prompt
prompt = "Explain cloud computing in simple terms."

# Send request to Amazon Bedrock
response = client.converse(
    modelId=model_id,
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

# Extract generated text
generated_text = response["output"]["message"]["content"][0]["text"]

print("Generated Text:")
print(generated_text)
