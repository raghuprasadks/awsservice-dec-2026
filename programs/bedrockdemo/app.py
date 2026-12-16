import streamlit as st
import boto3

client = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)

MODEL_ID = "apac.amazon.nova-lite-v1:0"

st.set_page_config(
    page_title="Kaushalya AI",
    page_icon="🤖"
)

st.title("Kaushalya AI Text Generator")
st.subheader("Powered by Amazon Bedrock")

task = st.selectbox(
    "Select content type",
    [
        "General Text",
        "Training Proposal",
        "Course Syllabus",
        "Professional Email",
        "Marketing Content",
        "Technical Explanation"
    ]
)

prompt = st.text_area(
    "Enter your prompt",
    height=180
)

temperature = st.sidebar.slider(
    "Temperature",
    0.0, 1.0, 0.5
)

max_tokens = st.sidebar.slider(
    "Maximum Tokens",
    128, 4096, 1024, 128
)

if st.button("Generate Text"):

    if not prompt.strip():
        st.warning("Please enter a prompt.")

    else:
        try:
            with st.spinner("Generating text..."):

                response = client.converse(
                    modelId=MODEL_ID,
                    system=[
                        {
                            "text":
                            "You are a professional content "
                            "writer for Kaushalya Technologies. "
                            "Do not invent company-specific facts."
                        }
                    ],
                    messages=[
                        {
                            "role": "user",
                            "content": [
                                {
                                    "text":
                                    f"Content type: {task}\n"
                                    f"Request: {prompt}"
                                }
                            ]
                        }
                    ],
                    inferenceConfig={
                        "maxTokens": max_tokens,
                        "temperature": temperature
                    }
                )

                result = response["output"]["message"]["content"][0]["text"]

                st.success("Text generated successfully")
                st.markdown(result)

                st.download_button(
                    "Download Generated Text",
                    data=result,
                    file_name="generated_content.txt"
                )

                st.write("Token Usage:")
                st.json(response.get("usage", {}))

        except Exception as e:
            st.error(str(e))
