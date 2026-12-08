import base64
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

load_dotenv()

vision_llm = ChatOpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
    model="Qwen/Qwen3-VL-8B-Instruct",
)

IMAGE_PATH = "1053.jpeg"  # <-- your actual filename

# Read and encode
with open(IMAGE_PATH, "rb") as f:
    image_bytes = f.read()
image_base64 = base64.b64encode(image_bytes).decode("utf-8")

print(f"Image size: {len(image_bytes)} bytes")
print(f"Sending {IMAGE_PATH} to Qwen3-VL-8B...")

# Build the message — .jpeg maps to image/jpeg
message = [
    HumanMessage(
        content=[
            {
                "type": "text",
                "text": "Extract all the text from this image. Return only the extracted text, no explanations.",
            },
            {
                "type": "image_url",
                "image_url": {"url": f"data:image/jpeg;base64,{image_base64}"},
            },
        ]
    )
]

response = vision_llm.invoke(message)
print("\n=== EXTRACTED TEXT ===")
print(response.content)