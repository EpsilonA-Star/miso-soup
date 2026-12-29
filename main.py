import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

# load api key and client

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key == None:
	raise RuntimeError ("OpenRouter API Key not found.")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

# user prompt call

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()

# track messages
messages = [
    {"role": "user", "content": args.user_prompt},
]

response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": f"{args.user_prompt}",
        }
    ],
)

# print output
print (f"Prompt tokens: {response.usage.prompt_tokens}")
print (f"Response tokens: {response.usage.completion_tokens}")
print (response.choices[0].message.content)
