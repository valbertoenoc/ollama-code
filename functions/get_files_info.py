import os
from google.genai import types

schema_get_file_info = types.FunctionDeclaration(
    name="get_files_info",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            )
        },
    ),
)

schema_json_get_file_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                }
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = "."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = (
        os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    )

    if not os.path.isdir(target_dir):
        print(f'Error: "{directory}" is not a directory')
        return

    if not valid_target_dir:
        print(
            f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        )
        return

    print(f"listing directory: {target_dir}")
    result = []
    for fname in os.listdir(target_dir):
        if fname in (".", ".."):
            continue

        abs_fname = os.path.join(target_dir, fname)
        file_size = os.path.getsize(abs_fname)
        file_is_dir = os.path.isdir(abs_fname)

        ls_line = f"- {fname}: file_size:{file_size} bytes, is_dir={file_is_dir}"
        result.append(ls_line)

    return "\n".join(result)
