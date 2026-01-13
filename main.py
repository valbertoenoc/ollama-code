import sys
import argparse

from prompts import system_prompt
from call_function import available_functions_json, available_functions_map

from ollama import ChatResponse, chat

# model = "functiongemma:270m"
# model = "ministral-3:3b"
# model = "qwen3-vl:4b"
model = "llama3.1:latest"

MAX_ITER = 20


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

    for i in range(MAX_ITER):
        response: ChatResponse = chat(
            model, messages=messages, tools=available_functions_json
        )

        if not response.done:
            raise RuntimeError("failed api request")

        response_msg = response.message.content
        messages.append({"role": "assistant", "content": response_msg})

        if args.verbose:
            print(f"user prompt: {contents}")
            print(f"prompt tokens: {response.prompt_eval_count}")
            print(f"response tokens: {response.eval_count}")

        tools = response.message.tool_calls
        if not tools:
            print(f"Final response: {response_msg}")
            break

        for tool in tools:
            function_name = tool.function.name or ""
            function_args = dict(tool.function.arguments) or {}
            function_args["working_directory"] = "./calculator"
            if function_to_call := available_functions_map.get(function_name):
                print(f"- Calling function: {function_name}({function_args})")
                if args.verbose:
                    print(f"- Arguments: {tool.function.name}({function_args})")
                function_result = function_to_call(**function_args)
                messages.append({"role": "assistant", "content": function_result})
                if args.verbose:
                    print(f"f -> {function_result}")
            else:
                print(f"function {function_name} not found.")

        if i >= MAX_ITER:
            print(
                "I've reached the maximum number of iterations. I was unable to solve this problem."
            )
            sys.exit(1)


if __name__ == "__main__":
    main()
