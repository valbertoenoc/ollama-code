import argparse
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API KEY not found.")

client = genai.Client(api_key=api_key)


def main():
    ap = argparse.ArgumentParser(description="Chatbot")
    ap.add_argument("user_prompt", type=str, help="User prompt")
    ap.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = ap.parse_args()

    contents = args.user_prompt
    messages = [types.Content(role="user", parts=[types.Part(text=contents)])]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt),
    )

    if not response.usage_metadata:
        raise RuntimeError("Failed API request")

    if args.verbose:
        print(f"User prompt: {contents}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    print(f"Response: {response.text}")


if __name__ == "__main__":
    main()
