import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        description="Reads file and outputs its content.",
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path relative to working directory (Which will be bassed by default).",
            ),
        },
        required=["file_path"],
    ),
)

schema_json_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads file and outputs its content.",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path relative to working directory (Which will be bassed by default).",
                },
            },
        },
    },
}

MAX_CHARS = 10000


def get_file_content(working_directory: str, file_path: str):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    is_valid_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    if not os.path.isfile(target_dir):
        print(f'Error: File not found or is not a regular file: "{file_path}"')
        return

    if not is_valid_dir:
        print(
            f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        )
        return

    content = ""
    with open(target_dir, "r") as f:
        content += f.read(MAX_CHARS)

        if f.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    return content
