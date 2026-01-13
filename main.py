import argparse

from prompts import system_prompt
from call_function import available_functions_json, available_functions_map

from ollama import ChatResponse, chat

# model = "functiongemma:270m"
model = "ministral-3:3b"


def main():
    ap = argparse.ArgumentParser(description="chatbot")
    ap.add_argument("user_prompt", type=str, help="user prompt")
    ap.add_argument("--verbose", action="store_true", help="enable verbose output")
    args = ap.parse_args()

    contents = args.user_prompt
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": contents},
    ]

    response: ChatResponse = chat(
        model, messages=messages, tools=available_functions_json
    )

    if not response.done:
        raise RuntimeError("failed api request")

    if args.verbose:
        print(f"user prompt: {contents}")
        print(f"prompt tokens: {response.prompt_eval_count}")
        print(f"response tokens: {response.eval_count}")

    tools = response.message.tool_calls
    if not tools:
        print(f"response: {response.message}")
        return

    for tool in tools:
        function_name = tool.function.name or ""
        function_args = dict(tool.function.arguments) or {}
        function_args["working_directory"] = "./calculator"
        if function_to_call := available_functions_map.get(function_name):
            print(f"calling function: {function_name}({function_args})")
            print(f"arguments: {tool.function.name}({function_args})")
            function_result = function_to_call(**function_args)
            print(f"f -> {function_result}")
        else:
            print(f"function {function_name} not found.")


if __name__ == "__main__":
    main()
