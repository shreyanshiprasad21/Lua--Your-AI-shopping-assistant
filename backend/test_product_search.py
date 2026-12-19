
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": (
                "Search the internet for three wireless headphones "
                "available in India under 5000 INR. "
                "Compare their advertised prices, features, "
                "store names and product links. "
                "If you cannot verify a price, say so. "
                "Do not invent products or links."
            )
        }
    ],
    tools=[{"type": "browser_search"}],
    tool_choice="required",
    temperature=0.2,
    max_completion_tokens=2048
)

print(response.choices[0].message.content)
